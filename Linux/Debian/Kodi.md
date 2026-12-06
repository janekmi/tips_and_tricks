# Kodi

**Note**: Tested on Raspberry Pi OS based on Debian 13 (trixie).

## kodi-inputstream-adaptive

Some plugins require a more recent InputStream Adaptive add-on which is provided in standard Debian repositories. deb-multimedia.org is a privately-maintained repository which provides the latest builds of some packages. This repository has a good record but you use it at your own responsibility.

### 1. Install the keyring.

You can get the latest release of the keyring here: Ref: https://deb-multimedia.org/ if necessary.

```sh
wget https://www.deb-multimedia.org/pool/main/d/deb-multimedia-keyring/deb-multimedia-keyring_2024.9.1_all.deb
# verify the checksum
dpkg -i deb-multimedia-keyring_2024.9.1_all.deb
```

### 2. Add repository.

e.g. as `/etc/apt/sources.list.d/deb-multimedia.sources`

```
Types: deb
URIs: https://www.deb-multimedia.org
Suites: trixie
Components: main non-free
Signed-By: /usr/share/keyrings/deb-multimedia-keyring.pgp
Enabled: yes
```

### 3. Install the prefered version of `kodi-inputstream-adaptive`

```sh
apt update
apt policy kodi-inputstream-adaptive
kodi-inputstream-adaptive:
  Installed: 21.5.9+ds-1
  Candidate: 1:21.5.26-dmo0+deb13u1
  Version table:
     1:21.5.26-dmo0+deb13u1 500
        500 https://www.deb-multimedia.org trixie/main arm64 Packages
 *** 21.5.9+ds-1 500
        500 http://deb.debian.org/debian trixie/main arm64 Packages
        100 /var/lib/dpkg/status
apt install kodi-inputstream-adaptive=1:21.5.26-dmo0+deb13u1
```

Ref: https://deb-multimedia.org/
