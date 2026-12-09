---
title: Imprint
description: Legal notice and contact details for this website.
main_class: prose
noindex: true
---
{%- assign mail = site.data.contact.links | where: 'icon', 'email' | first %}

<div class='imprint'>
    <h2>Imprint</h2>
    <div>
        <p>{{ site.data.contact.name }}<br>Stadtgartenring 27<br>44866 Bochum<br>Germany</p>
        <p>Email:&nbsp;<a href='{{ mail.url }}'>{{ mail.text }}</a><br>Phone:&nbsp;<a href='tel:+4915752011899'>+49&nbsp;(0)&nbsp;1575&nbsp;2011899</a></p>
    </div>
    <div>
        <h3>Editorial Responsibility</h3>
        <p>{{ site.data.contact.name }}<br>Stadtgartenring 27<br>44866 Bochum<br>Germany</p>
    </div>
</div>
