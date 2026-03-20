%define pkgname erubi
Summary:	Erubi is a ERB template engine for ruby
Name:		ruby-%{pkgname}
Version:	1.13.1
Release:	1
License:	MIT
Group:		Development/Languages
Source0:	https://rubygems.org/downloads/%{pkgname}-%{version}.gem
# Source0-md5:	2ca752e90652b2fa07b803af833abae6
URL:		https://github.com/jeremyevans/erubi
BuildRequires:	rpm-rubyprov
BuildRequires:	rpmbuild(macros) >= 1.665
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Erubi is a ERB template engine for ruby. It is a simplified fork of
Erubis.

%prep
%setup -q -n %{pkgname}-%{version}

%build
%__gem_helper spec

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{ruby_vendorlibdir},%{ruby_specdir}}
cp -a lib/* $RPM_BUILD_ROOT%{ruby_vendorlibdir}
cp -p %{pkgname}-%{version}.gemspec $RPM_BUILD_ROOT%{ruby_specdir}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG MIT-LICENSE README.rdoc
%{ruby_vendorlibdir}/erubi.rb
%{ruby_vendorlibdir}/erubi
%{ruby_specdir}/%{pkgname}-%{version}.gemspec
