Summary:	Manages ssh-agent to minimise passphrase entry for ssh
Name:		keychain
Version:	3.0.10
Release:	1
License:	GPLv2
Group:		Networking/Remote access
Url:		https://www.funtoo.org/en/security/%{name}/intro
Source0:	https://github.com/funtoo/keychain/archive/%{version}.tar.gz
Source1:	%{name}.profile.sh
Source2:	%{name}.profile.csh
Suggests:	openssh-askpass
Requires:	openssh-clients
Requires:	gnupg2
BuildArch:	noarch

BuildRequires:	make
BuildRequires:	python
Requires:	python
%description
Keychain is a manager for OpenSSH, ssh.com, Sun SSH and GnuPG agents.
It acts as a front-end to the agents, allowing you to easily have one
long-running agent process per system, rather than per login session.
This dramatically reduces the number of times you need to enter your
passphrase from once per new login session to once every time your
local machine is rebooted.

Run keychain once manually per user, after which keychain will run (quietly)
every time you log in (from a profile script).

Hint: If you get tired of keychain, delete ~/.keychain .

%prep
%setup -q

%build
# 3.0 is a Python zipapp. Point it at /usr/bin/python.
export PYTHON=python
export PYZ_INTERPRETER=/usr/bin/python
%make

%install
install -d -m 755 %{buildroot}%{_bindir}
install -m 755 %{name}.pyz %{buildroot}%{_bindir}/%{name}
install -d -m 755 %{buildroot}%{_sysconfdir}/profile.d
install -m 644 %{SOURCE1} %{buildroot}%{_sysconfdir}/profile.d/99%{name}.sh
install -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/profile.d/99%{name}.csh
install -d -m 755 %{buildroot}%{_mandir}/man1/
install -m 644 keychain.1 %{buildroot}%{_mandir}/man1/

%files
%doc README.md ChangeLog.md LICENSE
%{_bindir}/*
%{_sysconfdir}/profile.d/*
%{_mandir}/man1/%{name}*

