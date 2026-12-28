%{!?ngx_ver: %global ngx_ver 1.31.11}
%{!?ngx_rel: %global ngx_rel 1}

%global mod_ver     0.42
%global mod_dir     headers-more-nginx-module-%{mod_ver}
%global moddir      %{_libdir}/nginx/modules
%global _lto_cflags %{nil}

Name:           nginx-module-headers-more
Version:        %{ngx_ver}+%{mod_ver}
Release:        1%{?dist}
Summary:        Headers More dynamic module for nginx.org mainline
License:        BSD-2-Clause
URL:            https://github.com/openresty/headers-more-nginx-module

Source0:        https://nginx.org/packages/mainline/centos/10/SRPMS/nginx-%{ngx_ver}-%{ngx_rel}.el10.ngx.src.rpm#/nginx-%{ngx_ver}.srpm
Source1:        %{url}/archive/v%{mod_ver}/%{mod_dir}.tar.gz

BuildRequires:  cpio
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  openssl-devel
BuildRequires:  pcre2-devel
BuildRequires:  zlib-devel

Requires:       nginx-r%{ngx_ver}

%description
Headers More dynamic module for nginx %{ngx_ver}.

%prep
%setup -q -c -T
rpm2cpio %{SOURCE0} | cpio -idm --quiet nginx.spec '*nginx-%{ngx_ver}.tar.gz'
tar -xf nginx-%{ngx_ver}.tar.gz
tar -xf %{SOURCE1}
sed -i 's/-Werror//g' nginx-%{ngx_ver}/auto/cc/gcc

%build
opts=$(sed -n 's/^%%define BASE_CONFIGURE_ARGS //p' nginx.spec | grep -oE -- '--with-[a-z0-9_-]+')
test -n "$opts"
cd nginx-%{ngx_ver}
./configure $opts \
    --with-cc-opt="%{optflags}" \
    --with-ld-opt="%{build_ldflags}" \
    --add-dynamic-module=../%{mod_dir}
%make_build modules

%install
install -Dpm 0755 nginx-%{ngx_ver}/objs/ngx_http_headers_more_filter_module.so %{buildroot}%{moddir}/ngx_http_headers_more_filter_module.so

%files
%license %{mod_dir}/LICENSE
%{moddir}/ngx_http_headers_more_filter_module.so
