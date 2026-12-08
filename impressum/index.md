---
title: Impressum
main_class: prose
noindex: true
---
{%- assign mail = site.data.contact.links | where: 'icon', 'email' | first %}

## Impressum

Information according to §&nbsp;5 DDG and §&nbsp;18&nbsp;(1) MStV.

{{ site.data.contact.name }}<br>
Stadtgartenring 27<br>
44866 Bochum<br>
North Rhine-Westphalia, Germany

Email: [{{ mail.text }}]({{ mail.url }})

### Responsible for content

Responsible for the content according to §&nbsp;18&nbsp;(2) MStV: {{ site.data.contact.name }}, address as above.
