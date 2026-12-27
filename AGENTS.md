# AGENTS.md — Ansible provisioning for threadripper

This directory holds **local Ansible playbooks** that provision `10.25.1.12`
(hostname `threadripper`, Ubuntu 26.10).
All system changes must be made through these playbooks, not ad-hoc commands.

## Layout

- `site.yml` — entry point; imports playbooks in strict order.
- `inventory.ini` — host `10.25.1.12`, user `sq`, `become` via sudo.
- `group_vars/ravenhammer.yml` — tunable variables (subvolumes, excludes,
  package lists, Docker/userns-remap, Ollama image and environment).
- `playbooks/01_snapper.yml` — BTRFS subvolumes, root conversion + reboot,
  snapper config + baseline snapshot, hibernate swapfile, tmpfs `/tmp`.
- `playbooks/02_amd_driver.yml` — AMD Mesa/Vulkan + ROCm userspace.
- `playbooks/03_docker.yml` — subuid/subgid repair, `dockremap`, Docker +
  Compose v2, `--userns-remap=default` configured **before** first daemon run.
- `playbooks/04_amd_container_toolkit.yml` — AMD APT repo, `amd-container-toolkit`,
  CDI spec, udev permissions for remapped UIDs.
- `playbooks/05_ollama.yml` — `/opt/ravenhammer/ollama/docker-compose.yml` + host CLI install; never pulls/recreates a running container.
- `playbooks/06_general_config.yml` — FQDN, MOTD, netplan/systemd-networkd,
  lldpd, sudoers (`sq`, `freqy`), pubkey-only SSH, avahi mDNS, fwupd
  (`fwupdmgr` + `fwupd-refresh.timer` for metadata updates only; no auto-apply).
- `playbooks/09_ai_tools.yml` — system-wide AI CLIs/harnesses (npm globals:
  Claude Code, Codex, Copilot, OpenCode, OpenClaw, Qwen Code, deepseek-cli),
  Hermes Agent (official installer, exposed via `/usr/local/bin/hermes`),
  and Hugging Face CLI (`huggingface_hub[cli]` in a dedicated venv, exposed as `hf`).
- `playbooks/10_comfyui.yml` — ComfyUI compose stack under
  `/opt/ravenhammer/comfyui` (ROCm image by default), GPU via AMD CDI,
  loopback-only bind, data owned by remapped container UID; never pulls/recreates
  a running container.
- `playbooks/07_docs.yml` — collects `manifest/*` and generates `README.md`
  locally (plus copies `README.md` to `/opt/ravenhammer/` on the target).
  `AGENTS.md` is a plain static file in this repo root; no playbook installs it.
- `playbooks/08_desktop.yml` — opt-in (not in `site.yml`): Wayland, `kde-full`
  + KDE userland, SDDM on `plasmawayland`, Firefox, Google Chrome, `kitty`.
- `playbooks/files/subuid_fix.py` — idempotent non-overlapping subordinate range allocator.
- `playbooks/templates/` — Jinja2 templates for all managed files (resolved relative to `playbooks/`).

## Running

```sh
cd /home/sq/ansible
ansible-playbook site.yml
```

To run a single stage (respect dependencies!):

```sh
ansible-playbook playbooks/05_ollama.yml
```

## Ordering / safety rules

1. **Snapper first.** `01_snapper.yml` converts the BTRFS top-level root
   (`subvolid=5`) to a named `@` subvolume, updates `/etc/fstab`, `/etc/default/grub`
   (`rootflags=subvol=@ resume=UUID=... resume_offset=...`), adds a GRUB fallback
   entry for the old root, rebuilds initramfs, and reboots once. It then writes
   `/etc/snapper/configs/root` and ensures a baseline snapshot exists
   **before** any other packages are installed.
2. If `/` is not BTRFS, the entire snapper/subvolume block is skipped; `/tmp`
   tmpfs is still configured.
3. **Never expose GPU devices without checking userns-remap.** Docker runs with
   `--userns-remap=default`, so container root maps to host UID
   `165536`. `04_amd_container_toolkit.yml` adds a udev rule
   making `/dev/kfd` and `/dev/dri/*` mode `0666`, and `05_ollama.yml` chowns
   `/usr/share/ollama/.ollama` to `165536`.
   `--network=host` and `--privileged` are incompatible with userns-remap.
4. **Subordinate ID overlap.** `playbooks/files/subuid_fix.py` verifies `dockremap` does
   not overlap any other `/etc/subuid` or `/etc/subgid` range and adjusts it
   before Docker's first start. Do not hand-edit these files.
5. **Swap is for hibernate only.** A NOCOW BTRFS swapfile `/swap/swapfile`
   sized `RAM + 8G` lives in its own `@swap` subvolume mounted at `/swap`
   (a swapfile inside `@` makes `btrfs subvolume snapshot` fail with `EBUSY`).
   Kernel `resume=` / `resume_offset=` and
   `systemd/sleep.conf.d/99-no-auto-sleep.conf` enable manual
   `systemctl hibernate` while disabling automatic suspend/hybrid sleep.
6. **Ollama VRAM budget.** Two older AMD GPUs (~18–20 GB VRAM total): the
   compose file limits loaded models, context length, KV cache type, and
   parallelism. Vulkan is left enabled for gfx1010/gfx1031 compatibility;
   ROCm/HIP is used automatically if supported. The full `rocm` metapackage
   was skipped (308 MB `librocblas5`); see README.md "GPU / AMD-Vi notes" for
   ROCm/Vulkan status, CDI + udev details, and the harmless boot-time
   `AMD-Vi INVALID_DEVICE_REQUEST` from host bridge `0000:00:00.0`.
7. **Thermals / fans.** No Super I/O chassis-fan hwmon is exposed; CPU/chassis
   fans are controlled by X399 AORUS PRO BIOS Smart Fan 5, and the `amdgpu`
   driver manages the two GPU fan PWMs. Threadripper `Tctl` is ~27°C above
   `Tdie` (idle `Tdie` ~34°C / `Tctl` ~61°C is normal). See README.md
   "Thermals and fan control".
8. **Snapshot schedule.** No hourly timeline snapshots (`snapper-timeline.timer`
   disabled, `TIMELINE_CREATE="no"`). Snapshots are created by
   `/etc/apt/apt.conf.d/80snapper` (pre/post around apt changes),
   `snapper-boot.timer` (`OnBootSec=1`, one per boot), or manually with
   `sudo snapper -c root create --description "..."`. `snapper-cleanup.timer`
   runs 10 min after boot then daily, pruning to `NUMBER_LIMIT=30` snapshots.
9. **Networking is DHCP.** Netplan (`/etc/netplan/10-rhr-networkd.yaml`) sets
   DHCPv4/v6 + IPv4/IPv6 link-local on `en*`; the address can change (currently
   `10.25.1.12`). Do not set a static IP in the playbooks — prefer a DHCP
   reservation; see README.md for the manual static-IP procedure.
10. **No automatic sleep.** `06_general_config.yml` sets `AllowSuspend=no` /
    `AllowHybridSleep=no` in `sleep.conf.d/99-no-auto-sleep.conf`, ignores
    idle/lid/suspend keys in `logind.conf.d/99-no-auto-sleep.conf`, and sets
    KDE Powerdevil `AutoSuspendAction=0` for `sq` and `freqy`. Manual
    `systemctl hibernate` still works.

## Verification commands

```sh
findmnt -no OPTIONS /                 # expect subvol=@
btrfs subvolume list /
snapper -c root list
findmnt -no FSTYPE,SOURCE /tmp        # expect tmpfs
swapon --show; grep -o 'resume[^ ]*' /proc/cmdline; cat /sys/power/state
ps -eo args | grep '[d]ockerd'        # expect --userns-remap=default
docker info | grep -i runtime
amd-ctk gpu list
docker compose -f /opt/ravenhammer/ollama/docker-compose.yml ps
ss -ltnp | grep 11434                 # expect 127.0.0.1:11434 only
```

## Recovery

If booting the new `@` root fails, press `Esc` during the 5-second GRUB timeout
and select **Ubuntu (fallback: original root FS_TREE)**, then re-run
`playbooks/01_snapper.yml` after fixing the cause.
