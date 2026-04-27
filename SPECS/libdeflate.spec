%bcond_with     32bit

%bcond_without tests
%bcond_with mingw

Name:           libdeflate
Version:        1.25
Release:        1%{?dist}
Summary:        Fast DEFLATE/gzip/zlib library
Summary(ru):    Быстрая библиотека DEFLATE/gzip/zlib
License:        MIT
URL:            https://github.com/ebiggers/libdeflate
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

# RU: Добавляем версию библиотеки в mingw DLL.
# EN: Add library version to the MinGW DLL.
Patch0:         libdeflate-mingw-libver.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cmake
BuildRequires:  gcc

%if %{with tests}
BuildRequires:  zlib-devel
%endif

%if %{with mingw}
BuildRequires:  mingw32-filesystem
BuildRequires:  mingw32-gcc
BuildRequires:  mingw64-filesystem
BuildRequires:  mingw64-gcc
%endif

%description
libdeflate is a fast whole-buffer compression and decompression library
supporting DEFLATE, gzip and zlib formats.

%description -l ru
libdeflate — быстрая библиотека компрессии и декомпрессии буферов целиком,
поддерживающая форматы DEFLATE, gzip и zlib.

%package        devel
Summary:        Development files for libdeflate
Summary(ru):    Файлы для разработки libdeflate
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Development headers and build metadata for libdeflate.

%description -l ru -n %{name}-devel
Заголовочные файлы и метаданные сборки для libdeflate.

%package        utils
Summary:        libdeflate command-line tools
Summary(ru):    Утилиты командной строки libdeflate
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-utils
Command-line tools shipped with libdeflate.

%description -l ru -n %{name}-utils
Консольные утилиты, поставляемые вместе с libdeflate.

%if %{with mingw}
%package -n mingw32-%{name}
Summary:        MinGW32 libdeflate library
Summary(ru):    Библиотека libdeflate для MinGW32
BuildArch:      noarch

%description -n mingw32-%{name}
MinGW32 build of libdeflate.

%description -l ru -n mingw32-%{name}
Сборка libdeflate для MinGW32.

%package -n mingw32-%{name}-utils
Summary:        MinGW32 libdeflate tools
Summary(ru):    Утилиты libdeflate для MinGW32
BuildArch:      noarch

%description -n mingw32-%{name}-utils
MinGW32 command-line tools from libdeflate.

%description -l ru -n mingw32-%{name}-utils
Консольные утилиты libdeflate для MinGW32.

%package -n mingw64-%{name}
Summary:        MinGW64 libdeflate library
Summary(ru):    Библиотека libdeflate для MinGW64
BuildArch:      noarch

%description -n mingw64-%{name}
MinGW64 build of libdeflate.

%description -l ru -n mingw64-%{name}
Сборка libdeflate для MinGW64.

%package -n mingw64-%{name}-utils
Summary:        MinGW64 libdeflate tools
Summary(ru):    Утилиты libdeflate для MinGW64
BuildArch:      noarch

%description -n mingw64-%{name}-utils
MinGW64 command-line tools from libdeflate.

%description -l ru -n mingw64-%{name}-utils
Консольные утилиты libdeflate для MinGW64.

%{?mingw_debug_package}
%endif

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
cmake_opts="\
  -DLIBDEFLATE_BUILD_STATIC_LIB:BOOL=OFF \
  -DLIBDEFLATE_BUILD_SHARED_LIB:BOOL=ON \
  -DLIBDEFLATE_COMPRESSION_SUPPORT:BOOL=ON \
  -DLIBDEFLATE_DECOMPRESSION_SUPPORT:BOOL=ON \
  -DLIBDEFLATE_ZLIB_SUPPORT:BOOL=ON \
  -DLIBDEFLATE_GZIP_SUPPORT:BOOL=ON \
  -DLIBDEFLATE_FREESTANDING:BOOL=OFF \
  -DLIBDEFLATE_BUILD_GZIP:BOOL=ON \
  -DLIBDEFLATE_USE_SHARED_LIBS:BOOL=ON"

%cmake %{cmake_opts} \
%if %{with tests}
    -DLIBDEFLATE_BUILD_TESTS:BOOL=ON
%else
    -DLIBDEFLATE_BUILD_TESTS:BOOL=OFF
%endif
%cmake_build

%if %{with 32bit}
%cmake32 %{cmake_opts} \
%if %{with tests}
    -DLIBDEFLATE_BUILD_TESTS:BOOL=ON
%else
    -DLIBDEFLATE_BUILD_TESTS:BOOL=OFF
%endif
%cmake32_build
%endif

%if %{with mingw}
# RU: Сборка MinGW.
# EN: MinGW build.
%mingw_cmake %{cmake_opts} -DLIBDEFLATE_BUILD_TESTS:BOOL=OFF
%mingw_make
%endif

%install
%cmake_install
%if %{with 32bit}
%cmake32_install
%endif

%if %{with mingw}
%mingw_make_install
%mingw_debug_install_post
%endif

%check
%if %{with tests}
%ctest
%endif

%ldconfig_scriptlets

%files
%doc NEWS.md README.md
%license COPYING
%{_libdir}/libdeflate.so.0

%files devel
%{_includedir}/libdeflate.h
%{_libdir}/libdeflate.so
%{_libdir}/pkgconfig/libdeflate.pc
%{_libdir}/cmake/libdeflate/
%{_libdir}/libdeflate.a

%files utils
%{_bindir}/libdeflate-gzip
%{_bindir}/libdeflate-gunzip

%if %{with mingw}
%files -n mingw32-%{name}
%{mingw32_bindir}/libdeflate-0.dll
%{mingw32_libdir}/libdeflate.dll.a
%{mingw32_libdir}/pkgconfig/libdeflate.pc
%{mingw32_libdir}/cmake/libdeflate/
%{mingw32_includedir}/libdeflate.h

%files -n mingw32-%{name}-utils
%{mingw32_bindir}/libdeflate-gzip.exe
%{mingw32_bindir}/libdeflate-gunzip.exe

%files -n mingw64-%{name}
%{mingw64_bindir}/libdeflate-0.dll
%{mingw64_libdir}/libdeflate.dll.a
%{mingw64_libdir}/pkgconfig/libdeflate.pc
%{mingw64_libdir}/cmake/libdeflate/
%{mingw64_includedir}/libdeflate.h

%files -n mingw64-%{name}-utils
%{mingw64_bindir}/libdeflate-gzip.exe
%{mingw64_bindir}/libdeflate-gunzip.exe
%endif

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.25-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
