# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Reference Architecture Specification: EIRA & eGovERA'
copyright = '2026, European Commission, DIGIT'
html_show_sphinx = False
author = 'Interoperability Architecture Solutions Action'
# Release of this specification (the text)
release = '1.0.0'
# Version of the EIRA and eGovERA models that this specification applies to.
# Shown below the search box in the sidebar (see _templates/layout.html) and
# in the text through |eira-version|. Change it here only.
version = '7.0.0'
rst_epilog = f"""
.. |eira-version| replace:: v{version}
"""

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ['sphinx.ext.autosectionlabel',
    'sphinx.ext.githubpages',"sphinx_design"]

# Keep automatic section labels unique: prefix with the page name and
# only label chapters and main sections
autosectionlabel_prefix_document = True
autosectionlabel_maxdepth = 2

# Number figures automatically across the whole specification
numfig = True
numfig_secnum_depth = 0
numfig_format = {'figure': 'Figure %s'}

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

root_doc = 'index'


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
# Browser tab title: say which release of the specification this is
html_title = f'{project} – release {release}'
html_logo = 'images/media/logo.png'
html_static_path = ['_static']
html_css_files = ['custom.css']

html_theme_options = {
    'analytics_anonymize_ip': False,
    'logo_only': False,
    'prev_next_buttons_location': 'bottom',
    'style_external_links': True,
    'vcs_pageview_mode': '',
    'style_nav_header_background': '#1F6696',
    # Toc options
    'collapse_navigation': True,
    'sticky_navigation': True,
    'navigation_depth': 4,
    'includehidden': True,
    'titles_only': False,
}
