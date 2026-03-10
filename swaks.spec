Name:		swaks
Version:	20240103.0
Release:	1
Source0:	https://jetmore.org/john/code/swaks/files/swaks-%{version}.tar.gz
Summary:	Scriptable, transaction-oriented SMTP test tool
URL:		https://jetmore.org/john/code/swaks
License:	GPL-2.0
Group:		Servers
BuildArch:	noarch

%description
Swaks is a featureful, flexible, scriptable, transaction-oriented SMTP test
tool. It is free to use and licensed under the GNU GPLv2.

Features include:

* SMTP extensions including TLS, authentication, pipelining, PROXY, PRDR,
  and XCLIENT
* Protocols including SMTP, ESMTP, and LMTP
* Transports including UNIX-domain sockets, internet-domain sockets (IPv4 and
  IPv6), and pipes to spawned processes
* Completely scriptable configuration, with option specification via
  environment variables, configuration files, and command line

%prep
%autosetup -p1

%install
mkdir -p %{buildroot}%{_bindir}
install -c -m 755 swaks %{buildroot}%{_bindir}/

%files
%license LICENSE.txt
%{_bindir}/swaks
