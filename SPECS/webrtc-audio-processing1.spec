Name:           webrtc-audio-processing1
Version:        1.3
Release:        1%{?dist}
Summary:        Echo cancellation library
Summary(ru):    Библиотека эхоподавления
License:        BSD-3-Clause
URL:            http://www.freedesktop.org/software/pulseaudio/webrtc-audio-processing/
Source0:        http://freedesktop.org/software/pulseaudio/webrtc-audio-processing/webrtc-audio-processing-%{version}.tar.xz
Patch0:         https://src.fedoraproject.org/rpms/webrtc-audio-processing1/raw/rawhide/f/arches.patch
Patch1:         https://src.fedoraproject.org/rpms/webrtc-audio-processing1/raw/rawhide/f/65f002e.patch
Patch2:         https://src.fedoraproject.org/rpms/webrtc-audio-processing1/raw/rawhide/f/webrtc-audio-processing-1.3-gcc15.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  abseil-cpp-devel
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  meson

%description
webrtc-audio-processing is a library derived from the Google WebRTC project that
provides echo cancellation functionality. It is used, for example, by PulseAudio.

%description -l ru
webrtc-audio-processing — библиотека, производная от проекта Google WebRTC,
предоставляющая функциональность эхоподавления. Используется, например, в PulseAudio.

%package devel
Summary:        Development files for %{name}
Summary(ru):    Файлы разработки для %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains libraries and header files for developing
applications that use %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит библиотеки и заголовочные файлы для разработки
приложений, использующих %{name}.

%prep
%autosetup -p1 -n webrtc-audio-processing-%{version}

%build
%meson
%meson_build

%install
%meson_install

find %{buildroot} -type f -name '*.la' -delete
find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%{_fixperms} -c %{buildroot}

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING
%doc NEWS AUTHORS README.md
%{_libdir}/libwebrtc-audio-coding-1.so.3*
%{_libdir}/libwebrtc-audio-processing-1.so.3*

%files devel
%license COPYING
%{_includedir}/webrtc-audio-processing-1
%{_libdir}/libwebrtc-audio-coding-1.so
%{_libdir}/libwebrtc-audio-processing-1.so
%{_libdir}/pkgconfig/webrtc-audio-coding-1.pc
%{_libdir}/pkgconfig/webrtc-audio-processing-1.pc

%changelog
* Thu Jan 29 2026 NiceOS Team <niceos@ncsgp.ru> - 1.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
