# LUKS

## Setup

1. Format and open.

```sh
sudo cryptsetup luksFormat /dev/loop0
sudo cryptsetup luksOpen /dev/loop0 encrypted_data
```

2. Create a filesystem on top of it.

```sh
sudo mkfs.ext4 /dev/mapper/encrypted_data
```

3. Close.

```sh
sudo cryptsetup luksClose encrypted_data
```

Now you can open and mount it directly from GUI or configure an automount.

- Ref: https://binadit.com/tutorials/configure-linux-file-encryption-with-luks-and-cryptsetup-for-data-protection

## Automount on boot

- Ref: https://packages.debian.org/search?searchon=names&keywords=systemd-cryptsetup

> **Note**: Make sure to install systemd-crypto.


## Force ext4 to initialize

```sh
mount -o remount,init_itable=0 /media/jelly/38519879-a22a-4e9a-be33-98cd348e286f
```