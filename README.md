# threadripper — provisioning and hardware notes

Ansible-managed setup for `10.25.1.12` (threadripper), an AMD
Threadripper workstation running Ubuntu 26.10
(stonking), kernel `7.3.0-23-generic`.

## Hardware summary

- **CPU:** AMD Ryzen Threadripper 2970WX (24 cores / 48 threads, 4 NUMA nodes)
- **RAM:** 121 GiB
- **GPUs:** 2x AMD Radeon (Navi 22 / RX 6700 and Navi 10 / RX 5700 XT), ~18–20 GB VRAM total
- **Root storage:** 1.8 TiB BTRFS (`UUID=482e9693-148c-43cf-a580-4968d98eaa77`), separate ext4 `/boot` and EFI partition
- **Network:** `enp4s0` 1 GbE (10.25.1.12/23), plus 2x 10 GbE `ixgbe` (down)

Full details: `manifest/hardware-manifest.md` and `manifest/*.txt`.
Operational rules for AI agents: `AGENTS.md`.

## Provisioning

```sh
cd /home/sq/ansible
ansible-playbook site.yml
```

Run order is enforced by `site.yml`: snapper + baseline snapshot first, then AMD
graphics/ROCm, Docker with userns-remap, AMD container toolkit, Ollama, docs.

## BTRFS snapshots and `/tmp`

- Root was converted from BTRFS top-level `subvolid=5` to `@`, with separate
  subvolumes for `@home`, `@var_cache`, `@var_lib_docker`, `@var_log`, `@opt`,
  `@usr_share_ollama` (model weights), and `.snapshots` (snapper).
- `/etc/snapper/configs/root` snapshots `/` with `EXCLUDE` for home dirs
  (`home`, `root`), `/var/lib/docker`, caches, logs, `/tmp`, `/run`, `/opt`,
  and Ollama model weights.
- **When snapshots run:** no hourly timeline snapshots (`snapper-timeline.timer`
  is disabled and `TIMELINE_CREATE="no"`).
  - On apt changes: `/etc/apt/apt.conf.d/80snapper` creates `pre`/`post` pairs
    around package installs/upgrades/removals.
  - On boot: `snapper-boot.timer` (`OnBootSec=1`) — one boot snapshot.
  - Manual: `sudo snapper -c root create --description "..."`.
  - Cleanup: `snapper-cleanup.timer` runs 10 minutes after boot and then once
    per day (`OnUnitActiveSec=1d`), pruning to `NUMBER_LIMIT=30` snapshots.
- Snapshot commands:
  ```sh
  sudo snapper -c root list
  sudo snapper -c root create --description "before-upgrade"
  sudo snapper -c root rollback <number>
  ```
- `/tmp` is a bounded ephemeral tmpfs (`16G`, configured via
  `/etc/systemd/system/tmp.mount.d/override.conf`) and cleaned by `systemd-tmpfiles`.

## Hibernate

A NOCOW BTRFS swapfile `/swap/swapfile` in the dedicated `@swap` subvolume
(`/swap`), sized `RAM + 8G`, exists solely to
support hibernation. Keeping it outside `@` lets snapper snapshot the root
subvolume while swap is active. GRUB passes
`rootflags=subvol=@ resume=UUID=<root-uuid> resume_offset=<offset>` and
`/etc/systemd/sleep.conf.d/99-no-auto-sleep.conf` selects `HibernateMode=disk`.
Trigger hibernation manually with `sudo systemctl hibernate`. Do not use this
swapfile for normal swapping pressure.

**Automatic sleep is disabled globally:** `99-no-auto-sleep.conf` sets
`AllowSuspend=no`, `AllowSuspendThenHibernate=no`, `AllowHybridSleep=no`
(`AllowHibernation=yes` remains), `99-no-auto-sleep.conf` in
`logind.conf.d` ignores idle/lid/suspend-key actions, and KDE Powerdevil's
idle auto-suspend is set to `AutoSuspendAction=0` in `/home/{sq,freqy}/.config/powerdevilrc`.
To re-enable suspend, change `AllowSuspend=no` and the logind `Handle*` keys
back in group_vars/templates and re-run `playbooks/06_general_config.yml`.

## Docker and AMD GPU containers

- Docker uses `--userns-remap=default` from
  `/etc/systemd/system/docker.service.d/docker-override.conf`, configured before
  Docker's first start. `dockremap` subordinate UID/GID is
  `165536` (non-overlapping with `/etc/subuid` and `/etc/subgid`).
  Container root maps to this host UID; container processes never have host root.
- `amd-container-toolkit` (v1.4.x) generates `/etc/cdi/amd.json` so containers
  can request `--device amd.com/gpu=all` (or `gpus: all`). A udev rule sets
  `/dev/kfd` and `/dev/dri/*` to `0666` so the remapped UID can open them.
- ROCm 10.0 runtime tools (`rocm-smi`, `rocminfo`, `rocm-opencl-icd`, `libamdhip64-7`)
  from Ubuntu repositories are installed, along with Mesa Vulkan. The full `rocm`
  metapackage was intentionally skipped because it pulls a ~308 MB `librocblas5`
  plus LLVM dev tools on a very slow archive link; `rocm-smi --showproductname`
  therefore reports `get_name, Failed to load a library` while still listing both
  GPUs (`gfx1031` Navi 22 and `gfx1010` Navi 10).
- **GPU / AMD-Vi notes (revisit later):**
  - Confirmed backend from `docker logs ollama`: **Vulkan (RADV)** on both
    cards — `AMD Radeon RX 6700 XT (RADV NAVI22)` 12.0 GiB and
    `AMD Radeon RX 5700 XT (RADV NAVI10)` 8.0 GiB (20 GiB total). ROCm/HIP was
    not selected, so Vulkan is intentionally left enabled in the compose file;
    if ROCm/HIP support for `gfx1010` improves, it can be revisited.
  - `dmesg` shows `AMD-Vi: Event logged [INVALID_DEVICE_REQUEST device=0000:00:00.0]`
    at boot on this X399/Threadripper board. Source is the host bridge/root
    complex (`0000:00:00.0`), not either GPU; it is a known AMD-Vi early-boot
    quirk and does not affect `amdgpu`, Docker, or the container toolkit. If it
    ever needs silencing, add `iommu=pt` to `GRUB_CMDLINE_LINUX` and re-run
    `update-grub` (only relevant if doing VFIO passthrough otherwise).
  - To re-check GPU state: `rocm-smi --showproductname`, `amd-ctk gpu list`,
    `docker logs ollama`, `dmesg | grep -i 'AMD-Vi'`.

## Ollama

Compose file: `/opt/ravenhammer/ollama/docker-compose.yml`

```sh
docker compose -f /opt/ravenhammer/ollama/docker-compose.yml ps
docker compose -f /opt/ravenhammer/ollama/docker-compose.yml logs -f
```

- Image: `ollama/ollama:latest`, `restart: unless-stopped`
- Listens on `127.0.0.1:11434` on the host only (`-p 127.0.0.1:11434:11434`;
  `--net=host` is incompatible with userns-remap).
- Model data: `/usr/share/ollama/.ollama:/root/.ollama`, owned by host UID
  `165536`.
- VRAM-conserving environment: 1 loaded model, 1 parallel request, 8192 context,
  `q8_0` KV cache, flash attention, 5-minute keep-alive. Tune in
  `group_vars/ravenhammer.yml` and re-run `playbooks/05_ollama.yml`.
- Host CLI: `/usr/local/bin/ollama` (`ollama_cli_version: latest`)
  is installed client-only and talks to the Docker daemon on
  `127.0.0.1:11434`, so `ollama list`, `ollama ps`, `ollama run`, etc. work
  directly on the host. The host `ollama.service` is stopped/disabled/masked.
  `playbooks/05_ollama.yml` never pulls or recreates a running container; update
  the container explicitly with `docker compose -f ... pull && ... up -d`.

## ComfyUI

Compose file: `/opt/ravenhammer/comfyui/docker-compose.yml`

```sh
docker compose -f /opt/ravenhammer/comfyui/docker-compose.yml ps
docker compose -f /opt/ravenhammer/comfyui/docker-compose.yml logs -f
```

- Image: `yanwk/comfyui-boot:rocm`, `restart: unless-stopped`
- Listens on `127.0.0.1:8188` on the host only
  (`--net=host` is incompatible with userns-remap).
- Data: `/opt/ravenhammer/comfyui/data:/root` (ComfyUI models/input/output/custom_nodes),
  owned by host UID `165536`.
- GPU access uses the same AMD CDI device (`amd.com/gpu=all`) and udev
  permissions as Ollama. For older AMD GPUs, set `HSA_OVERRIDE_GFX_VERSION`
  in `comfyui_env` (`group_vars/ravenhammer.yml`) if ROCm does not detect the GPU.
- `playbooks/10_comfyui.yml` never pulls or recreates a running container; update
  explicitly with `docker compose -f /opt/ravenhammer/comfyui/docker-compose.yml pull && docker compose -f /opt/ravenhammer/comfyui/docker-compose.yml up -d`.

## SSH access

Example `~/.ssh/config` entry (adjust `HostName` if DHCP address changes):

```sshconfig
Host threadripper
    HostName 192.168.1.175
    User sq
    # ComfyUI (loopback-only on host)
    LocalForward 8188 127.0.0.1:8188
    # Ollama (loopback-only on host)
    LocalForward 11434 127.0.0.1:11434
```

Then:

```sh
ssh threadripper
# ComfyUI: http://127.0.0.1:8188
# Ollama:  http://127.0.0.1:11434
```

## Thermals and fan control

`lm-sensors` is installed (from `general_tools_packages`). At idle the machine
runs cool: CPU `Tdie` ~33–35°C, GPU edge/junction ~43–44°C at ~9 W with 0 RPM
fan (normal fanless idle), NVMe 34–42°C. Note that Threadripper's `Tctl`
sensor reads ~27°C higher than `Tdie` (~60–62°C at idle), so `Tctl` alone
looks hotter than it is.

There is **no Super I/O / chassis-fan hwmon chip** exposed here (`/sys/class/hwmon`
has only `k10temp`, `amdgpu`, and NVMe devices; no `it87`/`nct6775`), so
`fancontrol` has nothing to drive. CPU/chassis header fan curves are managed by
the X399 AORUS PRO BIOS ("Smart Fan 5"). The only Linux-visible PWMs are the
two GPU fans, managed automatically by the `amdgpu` driver. If OS-level fan
control is ever wanted, probe with `sudo sensors-detect --auto` (to check for
an enableable Super I/O chip) or set a custom GPU curve via
`/sys/class/hwmon/hwmon*/pwm1*` (not configured by these playbooks).

## Optional desktop (not part of `site.yml`)

`playbooks/08_desktop.yml` installs Wayland, `kde-full` (full KDE Plasma plus
KDE userland applications), `plasma-workspace-wayland`, SDDM configured for
`plasmawayland`, Firefox, Google Chrome, and the `kitty` terminal. It's opt-in
because the package download is large on this link:

```sh
ansible-playbook playbooks/08_desktop.yml
```

## General system configuration

- Hostname: `threadripper.rhr.local`; MOTD shows the RavenHammer Research
  internal-system / authorized-access disclaimer.
- Networking: netplan (`renderer: networkd`) configures all `en*` interfaces
  with DHCPv4, DHCPv6, IPv6 RA, and IPv4/IPv6 link-local addresses. The address
  is dynamic (currently `10.25.1.12/23`); a DHCP reservation on the router is
  recommended rather than a static client config. To set a static address
  manually (not applied by Ansible), edit `/etc/netplan/10-rhr-networkd.yaml`:
  ```yaml
  network:
    version: 2
    renderer: networkd
    ethernets:
      enp4s0:
        addresses: [10.25.1.12/23]
        routes:
          - to: default
            via: 10.25.0.1
        nameservers:
          addresses: [10.53.255.0]
        link-local: [ ipv4, ipv6 ]
        optional: true
  ```
  then run `sudo netplan apply` (note: Ansible's netplan task will overwrite
  this file on re-run unless you disable it).
- Console fonts: `kbd`, `console-setup`, `fonts-terminus`, and `fonts-unifont`
  are installed with UTF-8 Terminus 16 configured in `/etc/default/console-setup`.
- CLI tooling: `curl`, `wget`, `jq`, `ripgrep`, `parallel`, `git`, `htop`,
  `tmux`, `lm-sensors`, `nvme-cli`, `smartmontools`, `btrfs-progs`, `net-tools`,
  `bind9-dnsutils`, `fd-find`, `bat`, `tree`, `unzip`, `tcpdump`, `tshark`,
  `python3-pip`, `python3-venv`, `nodejs`, `npm` (tunable via
  `general_tools_packages` in `group_vars/ravenhammer.yml`).
- `lldpd` and `avahi-daemon` (mDNS) are installed and enabled at boot.
- `fwupd` (`fwupdmgr`) is installed with `fwupd-refresh.timer` enabled so
  firmware metadata/updates are pulled periodically; nothing is applied
  automatically (`sudo fwupdmgr update` when you choose to).
- `sq` and `freqy` both have `NOPASSWD: ALL` sudo via `/etc/sudoers.d/rhr-admins`;
  SSH accepts public keys only (`/etc/ssh/sshd_config.d/00-rhr-pubkey-only.conf`).
