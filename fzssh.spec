Summary:	SSH/SFTP library based on libfilezilla
Summary(pl.UTF-8):	Biblioteka SSH/SFTP bazująca na libfilezilla
Name:		fzssh
Version:	1.5.2
Release:	1
License:	AGPL v3+
Group:		Libraries
#Source0-dl:	https://fzssh.filezilla-project.org/download.php
Source0:	%{name}-%{version}.tar.xz
# Source0-md5:	5e2197b59050d91c17a2b8f6f442b45a
URL:		https://fzssh.filezilla-project.org/
BuildRequires:	gmp-devel >= 6.2
BuildRequires:	libargon2-devel
BuildRequires:	libfilezilla-devel >= 0.58.0
BuildRequires:	libstdc++-devel >= 6:8
BuildRequires:	meson >= 1.3
BuildRequires:	nettle-devel >= 3.10
BuildRequires:	ninja >= 1.5
BuildRequires:	pkgconfig
BuildRequires:	rpmbuild(macros) >= 2.042
Requires:	gmp%{?_isa} >= 6.2
Requires:	libargon2%{?_isa}
Requires:	libfilezilla%{?_isa} >= 0.58.0
Requires:	nettle%{?_isa} >= 3.10
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)


%description
fzssh is a SSH/SFTP library based on libfilezilla

This library is free software, it is distributed under the terms and
conditions of the GNU Affero General Public License v3+ with
attribution, see the library's README file for details.

fzssh is a cross-platform library for all major operating systems,
including but not limited to Linux, *BSD, macOS and Windows.

%description -l pl.UTF-8
fzssh to biblioteka SSH/SFTP oparta na libfilezilla.

Ta biblioteka jest wolnym oprogramowaniem, rozpowszechnianym na
warunkach licencji GNU Affero General Public License v3+ z uznaniem
autorstwa. Szczegółowe informacje znajdują się w pliku README
biblioteki.

fzssh to biblioteka wieloplatformowa dla wszystkich głównych systemów
operacyjnych, w tym między innymi Linuxa, *BSD, macOS i Windowsa.

%package devel
Summary:	Header files for fzssh library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki fzssh
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}
Requires:	libfilezilla-devel%{?_isa} >= 0.55.3
Requires:	libstdc++-devel%{?_isa} >= 6:8

%description devel
Header files for libfilezilla library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki libfilezilla.

%prep
%setup -q

%build
%meson

%meson_build

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc NEWS README
%{_libdir}/libfzssh-client.so.*.*.*
%{_libdir}/libfzssh-crypt.so.*.*.*
%{_libdir}/libfzssh.so.*.*.*

%files devel
%defattr(644,root,root,755)
%{_libdir}/libfzssh-client.so
%{_libdir}/libfzssh-crypt.so
%{_libdir}/libfzssh.so
%{_includedir}/fzssh
%{_pkgconfigdir}/libfzssh-client.pc
