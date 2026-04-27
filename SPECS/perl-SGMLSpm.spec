Name:           perl-SGMLSpm
Version:        1.03ii
Release:        1%{?dist}
Summary:        Perl library for parsing the output of nsgmls
Summary(ru):    Perl-библиотека для разбора вывода nsgmls

License:        GPL-2.0-or-later
URL:            https://metacpan.org/release/SGMLSpm
Source0:        https://cpan.metacpan.org/authors/id/D/DM/DMEGG/SGMLSpm-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl

Requires:       openjade

%description
Perl programs can use the SGMLSpm module to help convert SGML, HTML or XML
documents into new formats.

%description -l ru
Perl-программы могут использовать модуль SGMLSpm для упрощения преобразования
документов SGML, HTML или XML в новые форматы.

%prep
%setup -q -n SGMLSpm

%build
# RU: Пакет содержит Perl-модуль и скрипт; отдельная сборка не требуется.
# EN: The package contains a Perl module and a script; no separate build step required.
:

%install
install -d -m 0755 %{buildroot}%{_bindir} %{buildroot}%{perl_vendorlib}
make install_system \
    BINDIR=%{buildroot}%{_bindir} \
    PERL5DIR=%{buildroot}%{perl_vendorlib}

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%{_fixperms} %{buildroot}/*

%files
%license COPYING
%doc README
%{_bindir}/sgmlspl
%{perl_vendorlib}/SGMLS*
%{perl_vendorlib}/skel.pl

%changelog
* Wed Jan 28 2026 NiceOS Team <niceos@ncsgp.ru> - 1.03ii-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
