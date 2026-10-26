###########################################################################
# Copyright 2015 - 2026 IoT.bzh
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
###########################################################################

Name:    wifiap-binding
Version: 1.0.5
Release: 28%{?dist}
Summary: Provide a Redpesk wifi Access Point Binding
License: GPLv3
URL:     https://github.com/redpesk/redpesk-common/wifiap-binding
Source:  %{name}-%{version}.tar.gz

%global _afmappdir %{_prefix}/redpesk
%global coverage_dir %{_libexecdir}/redtest/%{name}/coverage_data
%global coverage_srcdir %{_libexecdir}/redtest/%{name}/sources

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  pkgconfig(json-c)
BuildRequires:  pkgconfig(afb-binding)
BuildRequires:  pkgconfig(librp-utils-json-c)
BuildRequires:  pkgconfig(afb-helpers4)
BuildRequires:  pkgconfig(liburcu)
BuildRequires:  afb-idl

Requires: afb-binder
Requires: hostapd
Requires: dnsmasq

%description
Provides a WiFi access point using hostapd and dnsmasq (for DHCP).

%package redtest
Summary: redtest package (coverage build)
Requires: lcov
Requires: findutils
Requires: afb-libpython
Requires: afb-test-py
Requires: kernel-modules-internal
Requires: hostapd
Requires: dnsmasq
Requires: wget
Requires: tar
%description redtest
This package contains binaries built with coverage instrumentation.

%prep
%autosetup -p 1

%build
# Build (no coverage)
mkdir build-no-coverage && cd build-no-coverage
%cmake \
  -DAFM_APP_DIR=%{_afmappdir} ..
%cmake_build
cd ..

# Build coverage (with coverage flags)
mkdir build-coverage && cd build-coverage
%cmake \
  -DCMAKE_BUILD_TYPE=Debug \
  -DCMAKE_C_FLAGS="--coverage -fPIC" \
  -DCMAKE_CXX_FLAGS="--coverage -fPIC" \
  -DAFM_APP_DIR=%{coverage_dir} ..
%cmake_build
cd ..

%install
# Install (base package)
cd build-no-coverage
%cmake_install
cd ..

# Install coverage build (for redtest package)
cd build-coverage
%cmake_install

# Copy the coverage files (.gcno) into the coverage_data directory for redtest
find . -name "*.gcno" -exec cp --parents {} %{buildroot}%{coverage_dir}/ \;
cd ..

# Package sources referenced by gcov metadata so lcov can resolve them on target
mkdir -p %{buildroot}%{coverage_srcdir}
cp -a src %{buildroot}%{coverage_srcdir}/

%files
%defattr(-,root,root,-)
%dir %{_afmappdir}/%{name}
%{_afmappdir}/%{name}/lib/
%{_afmappdir}/%{name}/.rpconfig/
%{_afmappdir}/%{name}/etc/wifiap-config.json
%{_datarootdir}/polkit-1/rules.d/nm-daemon.rules
%{_datarootdir}/polkit-1/rules.d/fd-daemon.rules
%{_afmappdir}/%{name}/var/wifi_setup.sh
%{_afmappdir}/%{name}/var/wifi_setup_test.sh

%files redtest
%defattr(-,root,root)
%{_libexecdir}/redtest/%{name}/run-redtest
%{_libexecdir}/redtest/%{name}/tests.py
%{coverage_dir}
%{coverage_srcdir}

%changelog

