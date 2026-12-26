# Hardware Manifest — threadripper

Collected by Ansible (`playbooks/06_docs.yml`) on 2026-12-26T10:30:39Z.

## System

| Field | Value |
| --- | --- |
| Hostname | threadripper |
| IP | 10.25.1.12 |
| OS | Ubuntu 26.10 (stonking) |
| Kernel | 7.3.0-23-generic |
| Architecture | x86_64 |
| BIOS / Firmware | F2 |

## CPU

```text
Architecture:                            x86_64
CPU op-mode(s):                          32-bit, 64-bit
Address sizes:                           43 bits physical, 48 bits virtual
Byte Order:                              Little Endian
CPU(s):                                  48
On-line CPU(s) list:                     0-47
Vendor ID:                               AuthenticAMD
Model name:                              AMD Ryzen Threadripper 2970WX 24-Core Processor
CPU family:                              23
Model:                                   8
Thread(s) per core:                      2
Core(s) per socket:                      24
Socket(s):                               1
Stepping:                                2
Microcode version:                       0x800820d
Frequency boost:                         enabled
CPU(s) scaling MHz:                      53%
CPU max MHz:                             4200.0000
CPU min MHz:                             2200.0000
BogoMIPS:                                5988.01
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush mmx fxsr sse sse2 ht syscall nx mmxext fxsr_opt pdpe1gb rdtscp lm constant_tsc rep_good nopl nonstop_tsc cpuid extd_apicid amd_dcm aperfmperf rapl pni pclmulqdq monitor ssse3 fma cx16 sse4_1 sse4_2 movbe popcnt aes xsave avx f16c rdrand lahf_lm cmp_legacy svm extapic cr8_legacy abm sse4a misalignsse 3dnowprefetch osvw skinit wdt tce topoext perfctr_core perfctr_nb bpext perfctr_llc mwaitx cpb hw_pstate ssbd ibpb vmmcall fsgsbase bmi1 avx2 smep bmi2 rdseed adx smap clflushopt sha_ni xsaveopt xsavec xgetbv1 clzero xsaveerptr arat npt lbrv svm_lock nrip_save tsc_scale vmcb_clean flushbyasid decodeassists pausefilter pfthreshold avic v_vmsave_vmload vgif overflow_recov succor smca sev sev_es
Virtualization:                          AMD-V
L1d cache:                               768 KiB (24 instances)
L1i cache:                               1.5 MiB (24 instances)
L2 cache:                                12 MiB (24 instances)
L3 cache:                                64 MiB (8 instances)
NUMA node(s):                            4
NUMA node0 CPU(s):                       0-5,24-29
NUMA node1 CPU(s):                       12-17,36-41
NUMA node2 CPU(s):                       6-11,30-35
NUMA node3 CPU(s):                       18-23,42-47
Vulnerability Gather data sampling:      Not affected
Vulnerability Ghostwrite:                Not affected
Vulnerability Indirect target selection: Not affected
Vulnerability Itlb multihit:             Not affected
Vulnerability L1tf:                      Not affected
Vulnerability Mds:                       Not affected
Vulnerability Meltdown:                  Not affected
Vulnerability Mmio stale data:           Not affected
Vulnerability Old microcode:             Not affected
Vulnerability Reg file data sampling:    Not affected
Vulnerability Retbleed:                  Mitigation; untrained return thunk; SMT vulnerable
Vulnerability Spec rstack overflow:      Mitigation; Safe RET
Vulnerability Spec store bypass:         Mitigation; Speculative Store Bypass disabled via prctl
Vulnerability Spectre v1:                Mitigation; usercopy/swapgs barriers and __user pointer sanitization
Vulnerability Spectre v2:                Mitigation; Retpolines; IBPB conditional; STIBP disabled; RSB filling; PBRSB-eIBRS Not affected; BHI Not affected
Vulnerability Srbds:                     Not affected
Vulnerability Tsa:                       Not affected
Vulnerability Tsx async abort:           Not affected
Vulnerability Vmscape:                   Mitigation; IBPB before exit to userspace
```

## Memory

```text
               total        used        free      shared  buff/cache   available
Mem:           121Gi       4.7Gi       8.6Gi        42Mi       109Gi       116Gi
Swap:          129Gi       684Ki       129Gi
```

## GPUs / PCI

```text
0c:00.0 VGA compatible controller [0300]: Advanced Micro Devices, Inc. [AMD/ATI] Navi 22 [Radeon RX 6700/6700 XT/6750 XT / 6800M/6850M XT] [1002:73df] (rev c1)
45:00.0 VGA compatible controller [0300]: Advanced Micro Devices, Inc. [AMD/ATI] Navi 10 [Radeon RX 5600 OEM/5600 XT / 5700/5700 XT] [1002:731f] (rev c1)
```

Full PCI tree: `manifest/lspci.txt`

## ROCm / GPU userspace

```text


============================ ROCm System Management Interface ============================
====================================== Product Info ======================================
GPU[0]		: Card Series: 		AMD Radeon RX 6700 XT
GPU[0]		: Card Model: 		0x73df
GPU[0]		: Card Vendor: 		Advanced Micro Devices, Inc. [AMD/ATI]
GPU[0]		: Card SKU: 		D5121100
GPU[0]		: Subsystem ID: 	-0x1bbb
GPU[0]		: Device Rev: 		0xc1
GPU[0]		: Node ID: 		4
GPU[0]		: GUID: 		30002
GPU[0]		: GFX Version: 		gfx1031
GPU[1]		: Card Series: 		AMD Radeon RX 5700 XT
GPU[1]		: Card Model: 		0x731f
GPU[1]		: Card Vendor: 		Advanced Micro Devices, Inc. [AMD/ATI]
GPU[1]		: Card SKU: 		N/A
GPU[1]		: Subsystem ID: 	0x5701
GPU[1]		: Device Rev: 		0xc1
GPU[1]		: Node ID: 		5
GPU[1]		: GUID: 		22570
GPU[1]		: GFX Version: 		gfx1010
==========================================================================================
================================== End of ROCm SMI Log ===================================
```

## Storage

```text
NAME        TYPE FSTYPE     SIZE MOUNTPOINT                   UUID
loop0       loop squashfs   1.5M /snap/hwctl/131              
loop1       loop squashfs  66.8M /snap/core24/2124            
loop2       loop squashfs  44.7M /snap/snapd/28254            
loop3       loop squashfs  60.7M /snap/core26/848             
loop4       loop squashfs     4K /snap/bare/5                 
loop5       loop squashfs  91.7M /snap/gtk-common-themes/1535 
loop6       loop squashfs 298.6M /snap/firefox/9387           
loop7       loop squashfs 205.2M /snap/mesa-2604/123          
loop8       loop squashfs 473.1M /snap/gnome-core26/40        
sda         disk            1.8T                              
├─sda1      part vfat         1G /boot/efi                    80C0-04FD
├─sda2      part ext4         4G /boot                        fdb01109-524b-4f78-a36e-3f617c9c165e
└─sda3      part btrfs      1.8T /var/log                     482e9693-148c-43cf-a580-4968d98eaa77
sdb         disk            1.8T                              
└─sdb1      part            1.8T                              
sdc         disk            1.8T                              
└─sdc1      part            1.8T                              
nvme2n1     disk          931.5G                              
└─nvme2n1p1 part xfs      931.5G                              9d0021f7-28c7-4558-88c3-898b7956c694
nvme1n1     disk          931.5G                              
└─nvme1n1p1 part xfs      931.5G                              b97f5c87-fc44-4e71-aa58-fcf3c3f6d672
nvme0n1     disk          931.5G                              
└─nvme0n1p1 part xfs      931.5G                              cb28ba3c-4d84-4147-a71c-6bf194545871
```

## Mounts

```text
TARGET                                                                                                             SOURCE                        FSTYPE      OPTIONS
/                                                                                                                  /dev/sda3[/@]                 btrfs       rw,relatime,ssd,discard=async,space_cache=v2,subvolid=257,subvol=/@
├─/run                                                                                                             tmpfs                         tmpfs       rw,nosuid,nodev,size=25483624k,nr_inodes=819200,mode=755,inode64
│ ├─/run/credentials/systemd-journald.service                                                                      none                          tmpfs       ro,nosuid,nodev,noexec,relatime,nosymfollow,size=1024k,nr_inodes=1024,mode=700,inode64,noswap
│ ├─/run/credentials/systemd-resolved.service                                                                      none                          tmpfs       ro,nosuid,nodev,noexec,relatime,nosymfollow,size=1024k,nr_inodes=1024,mode=700,inode64,noswap
│ ├─/run/credentials/systemd-networkd.service                                                                      none                          tmpfs       ro,nosuid,nodev,noexec,relatime,nosymfollow,size=1024k,nr_inodes=1024,mode=700,inode64,noswap
│ ├─/run/user/1000                                                                                                 tmpfs                         tmpfs       rw,nosuid,nodev,relatime,size=12741812k,nr_inodes=3185453,mode=700,uid=1000,gid=1000,inode64
│ │ └─/run/user/1000/doc                                                                                           portal                        fuse.portal rw,nosuid,nodev,relatime,user_id=1000,group_id=1000
│ ├─/run/user/109                                                                                                  tmpfs                         tmpfs       rw,nosuid,nodev,relatime,size=12741812k,nr_inodes=3185453,mode=700,uid=109,gid=111,inode64
│ ├─/run/snapd/ns                                                                                                  tmpfs[/snapd/ns]              tmpfs       rw,nosuid,nodev,size=25483624k,nr_inodes=819200,mode=755,inode64
│ │ ├─/run/snapd/ns/mesa-2604.mnt                                                                                  nsfs[mnt:[4026534523]]        nsfs        rw
│ │ └─/run/snapd/ns/firefox.mnt                                                                                    nsfs[mnt:[4026534524]]        nsfs        rw
│ └─/run/docker/netns/829daaf4251e                                                                                 nsfs[net:[4026534532]]        nsfs        rw
├─/snap/hwctl/131                                                                                                  /dev/loop0                    squashfs    ro,nodev,relatime,errors=continue,threads=single
├─/dev                                                                                                             devtmpfs                      devtmpfs    rw,nosuid,size=4096k,nr_inodes=15911455,mode=755,inode64
│ ├─/dev/mqueue                                                                                                    mqueue                        mqueue      rw,nosuid,nodev,noexec,relatime
│ ├─/dev/hugepages                                                                                                 hugetlbfs                     hugetlbfs   rw,nosuid,nodev,relatime,pagesize=2M
│ ├─/dev/shm                                                                                                       tmpfs                         tmpfs       rw,nosuid,nodev,inode64,usrquota
│ └─/dev/pts                                                                                                       devpts                        devpts      rw,nosuid,noexec,relatime,gid=5,mode=600,ptmxmode=000
├─/sys                                                                                                             sysfs                         sysfs       rw,nosuid,nodev,noexec,relatime
│ ├─/sys/kernel/tracing                                                                                            tracefs                       tracefs     rw,nosuid,nodev,noexec,relatime
│ ├─/sys/kernel/debug                                                                                              debugfs                       debugfs     rw,nosuid,nodev,noexec,relatime
│ ├─/sys/fs/fuse/connections                                                                                       fusectl                       fusectl     rw,nosuid,nodev,noexec,relatime
│ ├─/sys/kernel/security                                                                                           securityfs                    securityfs  rw,nosuid,nodev,noexec,relatime
│ ├─/sys/fs/cgroup                                                                                                 cgroup2                       cgroup2     rw,nosuid,nodev,noexec,relatime,nsdelegate,memory_recursiveprot,memory_hugetlb_accounting
│ ├─/sys/fs/pstore                                                                                                 none                          pstore      rw,nosuid,nodev,noexec,relatime
│ ├─/sys/firmware/efi/efivars                                                                                      efivarfs                      efivarfs    rw,nosuid,nodev,noexec,relatime
│ ├─/sys/fs/bpf                                                                                                    bpf                           bpf         rw,nosuid,nodev,noexec,relatime,mode=700
│ └─/sys/kernel/config                                                                                             configfs                      configfs    rw,nosuid,nodev,noexec,relatime
├─/proc                                                                                                            proc                          proc        rw,nosuid,nodev,noexec,relatime
│ └─/proc/sys/fs/binfmt_misc                                                                                       systemd-1                     autofs      rw,relatime,fd=40,pgrp=1,timeout=0,minproto=5,maxproto=5,direct,pipe_ino=27764
│   └─/proc/sys/fs/binfmt_misc                                                                                     binfmt_misc                   binfmt_misc rw,nosuid,nodev,noexec,relatime
├─/tmp                                                                                                             tmpfs                         tmpfs       rw,nosuid,nodev,size=16777216k,nr_inodes=1048576,inode64
├─/.snapshots                                                                                                      /dev/sda3[/.snapshots]        btrfs       rw,relatime,ssd,discard=async,space_cache=v2,subvolid=256,subvol=/.snapshots
├─/home                                                                                                            /dev/sda3[/@home]             btrfs       rw,relatime,ssd,discard=async,space_cache=v2,subvolid=258,subvol=/@home
├─/snap/core24/2124                                                                                                /dev/loop1                    squashfs    ro,nodev,relatime,errors=continue,threads=single
├─/var/cache                                                                                                       /dev/sda3[/@var_cache]        btrfs       rw,relatime,ssd,discard=async,space_cache=v2,subvolid=259,subvol=/@var_cache
├─/snap/snapd/28254                                                                                                /dev/loop2                    squashfs    ro,nodev,relatime,errors=continue,threads=single
├─/var/log                                                                                                         /dev/sda3[/@var_log]          btrfs       rw,relatime,ssd,discard=async,space_cache=v2,subvolid=261,subvol=/@var_log
├─/var/lib/docker                                                                                                  /dev/sda3[/@var_lib_docker]   btrfs       rw,relatime,ssd,discard=async,space_cache=v2,subvolid=260,subvol=/@var_lib_docker
│ └─/var/lib/docker/165536.165536/overlay2/94e29769744b2ac888dd48174b698086e4b470e13792ba5f8903c9aad16e06bc/merged overlay                       overlay     rw,relatime,lowerdir=/var/lib/docker/165536.165536/overlay2/l/S3FVLXDY27JHOOGUQTNTBCQQ2C:/var/lib/docker/165536.165536/overlay2/l/OFXAHVA7VXYOSOPASAXNUHVIGT:/var/lib/docker/165536.165536/overlay2/l/AIE7MLLRJQWVGOXPVPNBMNB7WQ:/var/lib/docker/165536.165536/overlay2/l/5RZ76B47RSJECNUP32FA7I3SS6:/var/lib/docker/165536.165536/overlay2/l/6LG7LE3SZX5JKAFULIAFT3M6TQ,upperdir=/var/lib/docker/165536.165536/overlay2/94e29769744b2ac888dd48174b698086e4b470e13792ba5f8903c9aad16e06bc/diff,workdir=/var/lib/docker/165536.165536/overlay2/94e29769744b2ac888dd48174b698086e4b470e13792ba5f8903c9aad16e06bc/work,nouserxattr
├─/opt                                                                                                             /dev/sda3[/@opt]              btrfs       rw,relatime,ssd,discard=async,space_cache=v2,subvolid=262,subvol=/@opt
├─/swap                                                                                                            /dev/sda3[/@swap]             btrfs       rw,relatime,ssd,discard=async,space_cache=v2,subvolid=265,subvol=/@swap
├─/usr/share/ollama/.ollama                                                                                        /dev/sda3[/@usr_share_ollama] btrfs       rw,relatime,ssd,discard=async,space_cache=v2,subvolid=263,subvol=/@usr_share_ollama
├─/boot                                                                                                            /dev/sda2                     ext4        rw,relatime
│ └─/boot/efi                                                                                                      /dev/sda1                     vfat        rw,relatime,fmask=0022,dmask=0022,codepage=437,iocharset=iso8859-1,shortname=mixed,errors=remount-ro
├─/snap/core26/848                                                                                                 /dev/loop3                    squashfs    ro,nodev,relatime,errors=continue,threads=single
├─/snap/bare/5                                                                                                     /dev/loop4                    squashfs    ro,nodev,relatime,errors=continue,threads=single
├─/snap/gtk-common-themes/1535                                                                                     /dev/loop5                    squashfs    ro,nodev,relatime,errors=continue,threads=single
├─/snap/firefox/9387                                                                                               /dev/loop6                    squashfs    ro,nodev,relatime,errors=continue,threads=single
├─/snap/mesa-2604/123                                                                                              /dev/loop7                    squashfs    ro,nodev,relatime,errors=continue,threads=single
└─/snap/gnome-core26/40                                                                                            /dev/loop8                    squashfs    ro,nodev,relatime,errors=continue,threads=single
```

## USB, DMI, OS release

- USB: `manifest/lsusb.txt`
- DMI / memory modules: `manifest/dmidecode.txt`
- OS release: `manifest/os_release.txt`

## Docker / Snapper / Hibernate

- `dockremap` subordinate UID/GID: `165536`
- Snapper configs and snapshots: `manifest/snapper_list.txt`
- BTRFS subvolumes: `manifest/btrfs_vols.txt`
- Swap / kernel resume: `manifest/swap.txt`
- Docker info: `manifest/docker_info.txt`
