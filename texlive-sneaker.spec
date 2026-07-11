%global tl_name sneaker
%global tl_revision 79247

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1
Release:	%{tl_revision}.1
Summary:	Configurable Sneakers with TikZ
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/pgf/contrib/sneaker
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/sneaker.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/sneaker.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The sneaker package provides a TikZ pic for drawing stylized sneakers in
an isometric-like perspective. The illustration is highly configurable
via a simple key-value interface, allowing users to customize colors,
shoelaces, velcro straps, decorative patterns (like bolts or stars),
stitching details, and even inline-skate wheels. It is ideal for
presentations, feature model illustrations, or as a visual gimmick in
LaTeX documents.

