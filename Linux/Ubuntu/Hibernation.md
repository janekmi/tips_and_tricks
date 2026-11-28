# Hibernation

The following procedure describes how to enable hibernation with LUKS enabled and a SWAP file.

1. Disable Secure Boot.

**Note**: Disabling Sacure Boot has its trade offs. Think before continuing.

```sh
cat /sys/kernel/security/lockdown
[none] integrity confidentiality # disabled -> good to go
```

If not you have to go to the UEFI menu aka BIOS and disable "Secure Boot".

2. WIP

4. Install and enable extension.

To get "Hibernate" option in the "Power Off" Gnome menu you have to install an extension.

```sh
apt update
apt install pipx
pipx install gnome-extensions-cli --system-site-packages
gext install 10398
gnome-extensions enable hibernate-power-menu@arnakazim
```

- https://vcfvct.wordpress.com/2026/10/13/ubuntu-26-04-hibernate-swapfile-suspend-then-hibernate/
- https://extensions.gnome.org/extension/10398/hibernate-power-menu/
