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

%bcond_with coverage

Name:    wifiap-binding
Version: 1.0.5
Release: 29%{?dist}
Summary: Provide a Redpesk wifi Access Point Binding
License: GPLv3
URL:     https://github.com/redpesk/redpesk-common/wifiap-binding
Source:  %{name}-%{version}.tar.gz

%global _afmappdir %{_prefix}/redpesk
%global coverage_dir %{_libexecdir}/redtest/%{name}/coverage_data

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
Summary: redtest package
Requires: %{name} = %{version}-%{release}
%if %{with coverage}
Requires: gcc
%endif
Requires: findutils
Requires: afb-libpython
Requires: afb-test-py
Requires: kernel-modules-internal
Requires: hostapd
Requires: dnsmasq
Requires: iw
Requires: procps-ng
Requires: iproute
%description redtest
This package contains the RedTest test suite for %{name}.

%prep
%autosetup -p 1

%build
mkdir build && cd build
%cmake \
%if %{with coverage}
  -DCMAKE_BUILD_TYPE=Debug \
  -DCMAKE_C_FLAGS="--coverage -fPIC" \
  -DCMAKE_CXX_FLAGS="--coverage -fPIC" \
%else
  -DCMAKE_BUILD_TYPE=Release \
%endif
  -DAFM_APP_DIR=%{_afmappdir} ..
%cmake_build
cd ..

%install
cd build
%cmake_install
cd ..

install -Dm755 redtest/gcov-total.sh \
  %{buildroot}%{_libexecdir}/redtest/%{name}/gcov-total.sh

%if %{with coverage}
# Copy gcov metadata into the redtest package.
mkdir -p %{buildroot}%{coverage_dir}
cd build
find . -name "*.gcno" -exec cp --parents {} %{buildroot}%{coverage_dir}/ \;
cd ..

# Enable coverage processing in the installed RedTest runner.
sed -i 's/^COVERAGE=no$/COVERAGE=yes/' \
  %{buildroot}%{_libexecdir}/redtest/%{name}/run-redtest
%endif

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
%{_libexecdir}/redtest/%{name}/gcov-total.sh
%{_libexecdir}/redtest/%{name}/tests.py
%if %{with coverage}
%{coverage_dir}
%endif

%changelog
