YasuhiroABE.myfavorite-setting
==============================

This role sets up my favorite settings for ubuntu.

1. Copy files
2. Install packages
3. Copy files, again
4. Setup something (setup files, manage user and group, etc.)
5. Setup network configurations
6. Execute commands

Requirements
------------

This role is tested on the following platforms.

### Ansible
- Version 2.21

### Distributions
- Ubuntu 26.04

Role Variables
--------------

### Defaults

    mfts_packages:
      - screen
      - plocate
      - net-tools
      - dnsutils
      - iproute2
      - lsof
      - tcpdump
      - nmap
      - binutils
      - cron-apt
      - openssh-server
    * These packages will be installed as default.

    mfts_add_apt_repositories: []
    * setup apt repository info as deb822 (*.sources) files by the deb822_repository module
    * Each item is a dict of deb822_repository parameters ("name", "uris" and "suites" are required),
      or a one-line string (e.g. "deb [arch=amd64 signed-by=/etc/apt/keyrings/foo.asc] https://... noble main")
    * e.g. { name: "docker", uris: "https://download.docker.com/linux/ubuntu", suites: "noble", components: "stable", signed_by: "/etc/apt/keyrings/docker.asc" }
    * One-line strings are also removed from the legacy *.list files written by the former apt_repository task.
    * "ppa:..." strings are no longer supported.

    mfts_remove_apt_repositories: []
    * remove old apt repository info
    * Each item is a dict with the "name" key, or a one-line string (same format as mfts_add_apt_repositories)

    mfts_additional_packages: []
    * Specified packages will be installed to the system.

    mfts_removal_packages: []
    * Specified packages will be removed from the system.

    mfts_locales:
      - en_US.UTF-8
      - ja_JP.UTF-8
    * The top item will also be passed to the update-locale command.

    mfts_timezone: "Asia/Tokyo"
    * This value will be passed to the *timezone* module.

    mfts_sshd_listen_ipaddr: ''
    * The sshd only listens on the specified ip address.

    mfts_hostname: "{{ inventory_hostname }}"
    * set up hostname by the ansible hostname module.

    mfts_additional_group: []
    * set up additional system group (e.g. [ "wireshark "])

    mfts_additional_groups: []
    * set up additional user's groups (e.g. { user: user01, groups: sudo })

    mfts_setup_directory: []
    mfts_setup_directory_after_packages: []
    * e.g. { path: "/etc/..", state: "directory", owner: "root", group: "root", mode: "0755" }

    mfts_copy_files: []
    mfts_copy_files_after_packages: []
    * set up file information which you want to copy
    * { src: "foo.txt", dest: "/tmp/foo.txt", owner: "root", group: "root", mode: "0644" }

    mfts_lineinfile_after_copyfiles: []  ## default: state: "present", insertbefore: ""
    mfts_lineinfile_after_packages: []
    * execute lineinfile module after copying files or installing packages
    * e.g. - { path: "/etc/ca-certificates.conf", regexp: "^local/www.example.com.crt$", line: "local/www.example.com.crt", state: "present", insertbefore: "" }

    mfts_blockinfile_after_copyfiles: []  ## default: state: "present", create: false
    mfts_blockinfile_after_packages: []
    * execute blockinfile module after copying files or installing packages
    * e.g.
       - path: "/root/.ssh/authorized_keys"
         block: |
           ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIKMzcXO0vn+qyfQPnvTba8f3E3Mvr8Wxd59Uw8HJZzRs user1@example.com
           ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIAsiu12OoGwyWtwzM53etTADfaDSr7jEtui7wwgafN3u user2@example.com

    mfts_replace_after_copyfiles: []
    mfts_replace_after_packages: []
    # e.g. - { path: "/sbin/dhclient-script", regexp: "^.*make_resolv_conf$", replace: "echo make_resolv_conf", before: "", after: "" }

    mfts_setup_symlinks_after_copyfiles: []
    mfts_setup_symlinks_after_packages: []
    # e.g. - { src: "/bin/bash", dest: "/usr/local/gnu/bin" }

    mfts_command_after_copyfiles: [] ## default: become: "no"
    mfts_command_after_packages: []
    * execute command after executing ilninfile module
    * e.g. - { command: "echo Hello", become: "no" }  ## Note: the default value of become is "no"

    mfts_sysctl_rules: []
    * set up syctl rules
    * e.g. { name: net.ipv4.ip_forward, value: 1 }

    mfts_ufw_packages: ["ufw"]
    * install the ufw deb package

    mfts_ufw_enable: false
    * If True, UFW changes the default policy to deny and enables UFW.
    * The mfts_ufw_{masquerade,dnat_portforwarding,snat_portforwarding}_rules are applied only when this is True.
    * The value is evaluated with the "bool" filter, so "yes"/"no" and "true"/"false" strings (e.g. from extra vars) are also accepted.

    mfts_ufw_enable_logging: ""
    * If True, UFW enables the logging "low" mode.
    * The value must be one of ["on","off","low","medium","high","full",True]
    * If "" (default) or False, the logging setting is not changed.

    mfts_ufw_allow_rules: []
    * e.g. { type: "allow", from_ip: "10.0.0.0/8" }

    mfts_ufw_service_rules: []
    * e.g. { type: "allow", port: 22, from_ip: "10.0.0.0/8", to_ip: "192.168.1.1/32" }

    mfts_ufw_broadcast_rules: []
    * e.g. { type: "allow", port: "67", interface: "enp2s0", direction: "in", proto: "tcp(default)" }

    mfts_ufw_incoming_forward_rules: []
    * e.g. { type: "allow", route: "yes(default)", to_ip: "192.168.1.22", to_port: "22", proto: "tcp(default)" }
    * interface_in and interface_out are optional.

    mfts_ufw_outgoing_forward_rules: []
    * e.g. { type: "allow", route: "yes(default)", from_ip: "192.168.1.22", from_port: "22", proto: "tcp(default)" }
    * interface_in and interface_out are optional.

    mfts_ufw_forward_rules: []
    * allow/deny forwarding packets from the src network to the dest network.
    * e.g. { type: "deny(default)", route: "yes(default)", src: "192.168.1.0/24", dest: "192.168.2.0/24" }

    mfts_ufw_masquerade_rules: []
    mfts_iptables_masquerade_rules: []
    * If set, the iptables enables ip masquerade for the specified interface. (See Note)
    * e.g. { interface: "enp1s0", source: "192.168.100.0/24" }

    mfts_ufw_dnat_portforwarding_rules: []
    mfts_iptables_dnat_portforwarding_rules: []
    * e.g. { in_interface: "enp1s0", incoming_port: "20022", dest_port: "22", dest: "192.168.1.22" }
	* See Note

    mfts_ufw_snat_portforwarding_rules: []
    mfts_iptables_snat_portforwarding_rules: []
    * { protocol: "tcp(default)", dest: "192.168.1.22", dest_port: "22", src: "192.168.1.1" }
	* See Note

    mfts_systemd_rules: [] ## default: enabled: "no", daemon_reload: "no"
    # e.g. { name: "nginx.service", state: "started", enabled: "yes", daemon_reload: "no" }

    mfts_cronjob_rules: []
    # e.g. { name: "echo hello", minute: "2", job: "echo Hello world!" }  ## Each time related default value is "*"

    mfts_command_atlast: []
    # same as mfts_command_after_copyfiles


Note
====
All of the NAT rules must also be stored in /etc/ufw/before.rules as for the "ufw reload" can be called.
The mfts_ufw_*_rules for NAT write these rules into /etc/ufw/before.rules only when mfts_ufw_enable is True.

Dependencies
------------

N/A

Example Playbook
----------------

### An example of a playbook.yaml file

    - hosts: all
      vars:
        mfts_sshd_listen_ipaddr: 192.168.0.1
      roles:
        - YasuhiroABE.myfavorite-setting

### Running a part of the role with tags

Each phase is in its own file under `tasks/` and is loaded with `import_tasks`, so you can pick phases with `--tags` / `--skip-tags`.

| Tag | Tasks file | Contents |
|-----|------------|----------|
| `hostname` | `01.hostname.yml` | hostname |
| `before_packages`, `files` | `02.before_packages.yml` | `mfts_setup_directory`, `mfts_copy_files`, `*_after_copyfiles` |
| `packages` | `03.packages.yml` | apt repositories, dist-upgrade, `mfts_packages`, `mfts_additional_packages`, `mfts_removal_packages` |
| `after_packages`, `files` | `04.after_packages.yml` | `mfts_copy_files_after_packages`, `*_after_packages` |
| `settings`, `locale` | `05.locale.yml` | `mfts_locales` |
| `settings`, `screen` | `06.screen.yml` | `/etc/screenrc` |
| `settings`, `timezone` | `07.timezone.yml` | `mfts_timezone` |
| `settings`, `cron_apt` | `08.cron_apt.yml` | cron-apt config |
| `settings`, `sshd` | `09.sshd.yml` | `mfts_sshd_listen_ipaddr`, password authentication disabled |
| `settings`, `groups` | `10.groups.yml` | `mfts_additional_group`, `mfts_additional_groups` |
| `settings`, `sysctl` | `11.sysctl.yml` | `mfts_sysctl_rules` |
| `firewall` | `12.firewall.yml` | ufw rules, iptables NAT, enabling ufw, ufw logging |
| `systemd` | `13.systemd.yml` | `mfts_systemd_rules` |
| `cron` | `14.cron.yml` | `mfts_cronjob_rules` |
| `command_atlast` | `15.command_atlast.yml` | `mfts_command_atlast` |

    ## apply only the firewall rules
    ansible-playbook site.yml --tags firewall
    ## skip apt upgrade and package installation
    ansible-playbook site.yml --skip-tags packages

Some phases depend on earlier ones. For example, `cron_apt` edits files that the `cron-apt` package installs in the `packages` phase. Run the whole role at least once on a new host.

### An example playbook of ufw firewall rules for nginx

    - hosts: all
      vars:
        mfts_ufw_enable: True
        mfts_ufw_enable_logging: True
        mfts_ufw_service_rules:
          - { type: "allow", port: "80", from_ip: "0.0.0.0/0", to_ip: "192.168.1.1/32" }
          - { type: "allow", port: "443", from_ip: "0.0.0.0/0", to_ip: "192.168.1.1/32" }

### An example playbook of copying TSL certificate and key files

    - hosts: all
      vars:
        mfts_additional_packages:
          - ca-certificates
          - nginx
        mfts_setup_directory:
          - { path: "/usr/share/ca-certificates/local", state: "directory", owner: "root", group: "root", mode: "0755" }
        mfts_copy_files:
          - { src: "{{ inventory_dir }}/files/nginx/server.conf", dest: "/etc/nginx/conf.d/server.conf", owner: "root", group: "root", mode: "0644" }
          - { src: "{{ inventory_dir }}/files/nginx/www.example.com.crt", dest: "/usr/share/ca-certificates/local/www.example.com.crt", owner: "root", group: "root", mode: "0644" }
          - { src: "{{ inventory_dir }}/files/nginx/www.example.com.nopass.key", dest: "/etc/ssl/private/www.example.com.nopass.key", owner: "root", group: "root", mode: "0640" }
        mfts_lineinfile_after_copyfiles:
          - { path: "/etc/ca-certificates.conf", regexp: "^local/www.example.com.crt$", line: "local/www.example.com.crt" }
        mfts_command_after_copyfiles:
          - { command: "/usr/sbin/update-ca-certificates", become: "yes" }
        mfts_systemd_rules:
          - { name: "nginx.service", state: "started", enabled: "yes", daemon_reload: "no" }
      roles:
        - YasuhiroABE.myfavorite-setting

### An example playbook of ssh gateway

We assume the following network structure.

* Clients
  * IP Range (10.1.0.0/16)
* Ansible targe server (gateway server)
  * IP1 (10.1.0.22/24, enp1s0)
  * IP2 (10.2.0.22/24, enp2s0)
* Internal SSH Server
  * IP (10.2.0.122/24)
  * Default Gateway (10.2.0.1)

A client can execute the following command to connect to the internal ssh server throught the gateway.

    $ ssh -p 10022 user@10.1.0.22

The following YAML file can be apply to the gateway server.

    - hosts: all
      vars:
        mfts_hostname: "gateway"
        mfts_sshd_listen_ipaddr: 10.1.0.22
        mfts_sysctl_rules:
        - { name: net.ipv4.ip_forward, value: 1 }
        mfts_additional_packages:
          - iptables-persistent
        mfts_ufw_enable: True
        mfts_ufw_enable_logging: True
        mfts_ufs_allow_rules:
          - { type: "allow", from_ip: "10.2.0.0/16" }
        mfts_ufw_service_rules:
          - { type: "allow", port: "22", from_ip: "10.1.0.0/16", to_ip: "10.1.0.22/32" }
          - { type: "allow", port: "10022", from_ip: "10.1.0.0/16", to_ip: "10.2.0.122/32" }
        mfts_ufw_incoming_forward_rules:
          - { type: "allow", to_ip: "10.2.0.122", to_port: "22" }
        mfts_ufw_outgoing_forward_rules:
          - { type: "allow", from_ip: "10.2.0.122", from_port: "22" }
        mfts_iptables_dnat_portforwarding_rules:
          - { in_interface: "enp1s0", incoming_port: "10022", dest_port: "22", dest: "10.2.0.122" }
        mfts_iptables_snat_portforwarding_rules:
          - { dest_port: "22", dest: "10.2.0.122", src: "10.2.0.22" }
        mfts_iptables_masquerade_rules:
          - { interface: "enp1s0", source: "10.2.0.0/24" }
        mfts_command_after_copyfiles:
          - { command: "/usr/sbin/iptables-save | tee /etc/iptables/rules.v4", become: "yes" }
      roles:
        - YasuhiroABE.myfavorite-setting

License
-------

Apache License 2.0

Author Information
------------------

[Yasuhiro ABE](http://www.yasundial.org/foaf.xml)
