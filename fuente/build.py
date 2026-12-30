import re, json, base64, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from content import EN, ES, CLIENTS, SOL_KEYS
from clients import CLIENT_FILES
from content_v2 import ES_V2, EN_V2, SOL_V2
ES.update(ES_V2); EN.update(EN_V2)
# v22 · "consumer health" visible; "farma/pharma" solo en metadatos (title, description, JSON-LD)
import re as _re
def _ch(v, es):
    if isinstance(v, str):
        if es:
            v = v.replace("Farma y consumer health", "Consumer health")
            v = _re.sub(r"\bfarma\b", "consumer health", v); v = _re.sub(r"\bFarma\b", "Consumer health", v)
        else:
            v = v.replace("Pharma & Consumer Health", "Consumer Health").replace("Pharma &amp; Consumer Health", "Consumer Health")
            v = _re.sub(r"\bPharma\b", "Consumer Health", v); v = _re.sub(r"\bpharma\b", "consumer health", v)
        return v
    if isinstance(v, list): return [_ch(x, es) for x in v]
    if isinstance(v, tuple): return tuple(_ch(x, es) for x in v)
    if isinstance(v, dict): return {k: _ch(x, es) for k, x in v.items()}
    return v
for _k in list(ES): ES[_k] = _ch(ES[_k], True)
for _k in list(EN): EN[_k] = _ch(EN[_k], False)
ES['meta_desc'] = "Consultora de Digital Commerce e IA para consumo masivo, belleza, farma, consumer health y mascotas: góndola digital, Amazon, Mercado Libre y retail media."
EN['meta_title'] = "BeOn | Digital Commerce & AI for CPG, Beauty, Pharma, Consumer Health & Pet Care"
EN['meta_desc'] = "Digital Commerce and AI consultancy for CPG, Beauty, Pharma, Consumer Health and Pet Care brands: digital shelf, Amazon, Mercado Libre and retail media."

SRC = HERE
OUT = os.path.dirname(HERE)
tpl = open(f'{SRC}/template.html', encoding='utf-8').read()
IMGS = {k: 'data:image/png;base64,' + base64.b64encode(open(f'{SRC}/img/out_{k}.png', 'rb').read()).decode()
        for k in ['beon', 'beon_tag', 'dcomm', 'ai', 'amvo', 'cace', 'cybervadis', 'gptw', 'aecoc', 'cioreview']}
# logos de las soluciones (blancos, tomados de la presentación institucional)
SL_NAMES = {'pes': 'PeS · Perfect eStores', 'dst': 'Digital Sales Tracking', 'gps': 'dComm GPS', 'iq': 'dComm IQ · Digital Commerce IQ',
            'pdp': 'eContent PDP Booster', 'factory': 'eContent Factory', 'ecatalog': 'eCatalog', 'estore': 'eStore Management',
            'rmh': 'Retail Media Hub', 'blackbelt': 'dComm Black Belt Program'}
for _k in SL_NAMES:
    IMGS['sl_' + _k] = 'data:image/png;base64,' + base64.b64encode(open(f'{SRC}/sollogos/{_k}.png', 'rb').read()).decode()
def sl(k, cls='sl'):
    return f'<img class="{cls}" src="{IMGS["sl_" + k]}" alt="{SL_NAMES[k]}" loading="lazy">'
NODE_LOGOS = [['pes', 'dst'], ['gps', 'iq'], ['pdp', 'factory'], ['ecatalog', 'estore'], ['rmh']]
SOL_LOGOS = {'strategic-advisory': ['gps', 'iq'], 'upskilling': ['blackbelt'], 'pes': ['pes'], 'econtent': ['pdp', 'factory'],
             'ecatalog': ['ecatalog'], 'estore': ['estore'], 'retail-media': ['rmh'], 'digital-sales-tracking': ['dst']}

ICONS = {
 'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
 'spark': '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
 'chart': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 'bolt': '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 'star': '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
}

def tags(lst): return ''.join(f'<span class="tag">{t}</span>' for t in lst)


def li(lst): return ''.join(f'<li>{x}</li>' for x in lst)

def compose_v2(L, d):
    S = L['sols']
    d['eng1_list'] = li(L['eng1_list']); d['eng2_list'] = li(L['eng2_list'])
    d['wn_y_list'] = li(L['wn_y_list']); d['wn_t_list'] = li(L['wn_t_list'])
    d['wn_cards'] = ''.join(f'<div class="win"><b>{t}</b><p>{p}</p></div>' for t, p in L['wn_cards'])
    d['eco_nodes'] = ''.join(
        f'<button class="eco-node n{i+1}" type="button" data-go="{sols[0][1]}"><span class="n">{n} · {v}</span><h3>{t}</h3>'
        f'<span class="sols">{"".join(sl(k) for k in NODE_LOGOS[i])}</span></button>'
        for i, (n, v, t, sols) in enumerate(L['eco_nodes']))
    d['sol_anchors'] = ''.join(f'<span id="{s}" class="anchor" aria-hidden="true"></span>' for s in SOL_V2)
    d['sol_tabs'] = ''.join(
        f'<button type="button" role="tab" data-tab="{s}" aria-selected="{"true" if i==0 else "false"}"{" class=\"on\"" if i==0 else ""}><small>{S[s]["prio"]}</small>{S[s]["name"]}</button>'
        for i, s in enumerate(SOL_V2))
    panels = []
    for i, s in enumerate(SOL_V2):
        x = S[s]
        panels.append(f'''<div id="p-{s}" class="tab-body{' on' if i == 0 else ''}" role="tabpanel">
        <div class="sol-logos">{''.join(sl(k) for k in SOL_LOGOS[s])}</div>
        <h3>{x['name']}</h3><p class="tagline">{x['tagline']}</p>
        <div class="ficha">
          <div class="fx prob wide"><h4>{L['lbl_prob']}</h4><p>{x['prob']}</p></div>
          <div class="fx wide"><h4>{L['lbl_do']}</h4><ul>{li(x['do'])}</ul></div>
          <div class="fx"><h4>{L['lbl_get']}</h4><p>{x['get']}</p></div>
          <div class="fx"><h4>{L['lbl_plug']}</h4><p>{x['plug']}</p></div>
          <div class="fx proof wide"><h4>{L['lbl_proof']}</h4><p>{x['proof']}</p></div>
        </div>
        <div style="margin-top:24px"><a href="#contact" class="btn-t" data-topic="{s}">{L["sol_cta"]}</a>{f'<a class="sol-more" href="{L["sol_pages"][s]}">{L["sol_more"].format(n=x["name"])}</a>' if L.get("sol_pages") else ''}</div></div>''')
    d['solution_panels'] = '\n'.join(panels)
    d['nav_solutions'] = ''.join(f'<a href="#{s}" data-go="{s}">{S[s]["name"]}</a>' for s in SOL_V2)
    d['foot_solutions'] = ''.join(f'<li><a href="#{s}" data-go="{s}">{S[s]["name"]}</a></li>' for s in SOL_V2)
    def startname(k): return ' + '.join(S[p]['name'] for p in k.split('+'))
    d['entry_buttons'] = ''.join(
        f'<button type="button" class="entry-btn{" on" if i==0 else ""}" role="tab" data-e="e{i+1}">{q}</button>'
        for i, (q, *_r) in enumerate(L['entries']))
    d['entry_panels'] = ''.join(
        f'<div class="entry-panel{" on" if i==0 else ""}" id="e{i+1}" role="tabpanel"><p class="q">{L["en_quote"]} {q}</p>'
        f'<div class="row"><span>{L["en_lbl_start"]}</span><b>{startname(k)}</b></div>'
        f'<div class="row"><span>{L["en_lbl_first"]}</span><p>{f}</p></div>'
        f'<div class="row"><span>{L["en_lbl_next"]}</span><p>{n}</p></div>'
        f'<button type="button" class="btn-t" data-go="{k.split("+")[0]}">{L["sol_eyebrow"]}: {startname(k)}</button></div>'
        for i, (q, k, f, n) in enumerate(L['entries']))
    d['ways_cards'] = ''.join(
        f'<div class="way"><span class="wt">{t}</span><h4>{h}</h4><p class="wq">{w}</p><details class="more"><summary>{L["more_lbl"]}</summary><dl><dt>{L["wk_for"]}</dt><dd>{f}</dd><dt>{L["wk_ex"]}</dt><dd>{e}</dd></dl></details></div>'
        for t, h, w, f, e in L['ways'])
    d['proof_cards'] = ''.join(f'<div class="pcard"><span class="big">{n}</span><p>{p}</p><span class="by">{by}</span></div>' for n, p, by in L['proof'])
    d['ai_stats'] = ''.join(f'<div class="ai-stat"><b>{n}</b><p>{p}</p><small>{s}</small></div>' for n, p, s in L['ai_stats'])
    d['ai_rules'] = ''.join(f'<li><b>{t}</b><span>{p}</span></li>' for t, p in L['ai_rules'])
    d['ai_steps'] = ''.join(f'<li><b>{w}</b><span>{p}</span></li>' for w, p in L['ai_steps'])
    d['ab_figs'] = ''.join(f'<div class="fig"><b>{n}</b><span>{t}</span></div>' for n, t in L['figs'])
    d['offices'] = ''.join(f'<div class="office{" hq" if hq else ""}"><b>{c}</b><span>{k}</span><address>{a}</address></div>' for c, k, a, hq in L['offices'])
    d['doors'] = ''.join(
        f'<div class="door"><img src="{IMGS[img]}" alt="BeOn {"dComm" if img=="dcomm" else "AI"}"><span class="dsub">{sub}</span><details class="mcol door-steps" open><summary>{L["steps_lbl"]}</summary><ol>'
        + ''.join(f'<li><i>0{j+1}</i><div><b>{t}</b><span>{p}</span></div></li>' for j, (t, p) in enumerate(steps))
        + f'</ol></details><a href="#contact" class="btn btn-p" data-topic="{tp}">{cta}</a></div>'
        for img, sub, steps, cta, tp in L['doors'])
    d['topic_options'] = ''.join(f'<option data-k="{k}">{lab or S[k]["name"]}</option>' for k, lab in L['topics'])

    # ── preguntas frecuentes + datos estructurados (AEO/GEO) ──
    d['faq_items'] = ''.join(f'<details><summary>{q}</summary><div class="ans"><p>{a}</p></div></details>' for i, (q, a) in enumerate(L['faq']))
    import html as _h
    plain = lambda s: _h.unescape(re.sub(r'<[^>]+>', '', s)).strip()
    es = L['lang'].startswith('es')
    home = 'https://www.beonglobal.co' + ('/' if es else '/en/')
    org = {"@type": "Organization", "@id": "https://www.beonglobal.co/#org", "name": "BeOn", "alternateName": "BeOn Global",
           "url": "https://www.beonglobal.co/", "logo": "https://www.beonglobal.co/logo-beon.png", "email": "hello@beon.la", "telephone": "+34 626 686 756",
           "slogan": "Tomorrow's Growth. Today.", "description": plain(L['faq'][0][1]),
           "sameAs": ["https://www.linkedin.com/company/beon-digital-transformation-partners/", "https://www.instagram.com/beon.global",
                      "https://www.facebook.com/beon.global", "https://www.youtube.com/@beonglobal"],
           "areaServed": ["Latin America", "Europe", "Middle East"],
           "knowsAbout": ["Digital Commerce", "eCommerce", "Digital Shelf Analytics", "Retail Media", "eContent", "SEO", "Answer Engine Optimization (AEO)",
                          "Generative Engine Optimization (GEO)", "Agentic commerce", "Amazon", "Mercado Libre", "Commercial AI", "CPG", "Beauty", "Pharma", "Consumer Health", "Farma", "Pet Care"],
           "address": [{"@type": "PostalAddress", "streetAddress": "Jujuy 294, 3er piso", "addressLocality": "Acassuso, Buenos Aires", "postalCode": "B1641CCF", "addressCountry": "AR"},
                       {"@type": "PostalAddress", "streetAddress": "Miraflores 130, Piso 22", "addressLocality": "Santiago", "postalCode": "8320215", "addressCountry": "CL"},
                       {"@type": "PostalAddress", "streetAddress": "Circuito Cirujanos 42", "addressLocality": "Naucalpan de Juárez", "postalCode": "53100", "addressCountry": "MX"},
                       {"@type": "PostalAddress", "streetAddress": "C/ Joaquín Zurita 32", "addressLocality": "Boadilla del Monte, Madrid", "postalCode": "28660", "addressCountry": "ES"}],
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": "BeOn dComm · BeOn AI", "itemListElement": [
               {"@type": "Offer", "itemOffered": {"@type": "Service", "name": S[s]['name'], "description": plain(S[s]['tagline'] + ' ' + S[s]['get']), "url": ('https://www.beonglobal.co' + L['sol_pages'][s]) if L.get('sol_pages') else home + '#' + s}} for s in SOL_V2] + [
               {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "BeOn AI · AI Commercial Opportunity Assessment", "description": plain(L['ai_offer_p']), "url": home + '#ai'}}]}}
    site = {"@type": "WebSite", "@id": home + "#web", "url": home, "name": "BeOn", "inLanguage": "es-419" if es else "en", "publisher": {"@id": "https://www.beonglobal.co/#org"}}
    faq = {"@type": "FAQPage", "@id": home + "#faq", "inLanguage": "es-419" if es else "en",
           "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in L['faq']]}
    d['jsonld'] = json.dumps({"@context": "https://schema.org", "@graph": [org, site, faq]}, ensure_ascii=False).replace('</', '<\\/')

def build(L, out):
    d = {k: v for k, v in L.items() if isinstance(v, str)}
    d['marquee'] = ''.join(f'<span{" class=\"hi\"" if m in L["marquee_hi"] else ""}>{m.replace("&","&amp;")}</span>' for m in L['marquee_items'])
    d['why_cards'] = ''.join(
        f'<details class="why-card mcol rv" open><summary><div class="why-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[ic]}</svg></div><h3>{t}</h3></summary><p>{p}</p></details>'
        for ic, t, p in L['why4'])
    import os
    LD = f'{SRC}/clientlogos'
    def cell(fn, name):
        fp = f'{LD}/{fn}.png'
        if os.path.exists(fp):
            return f'<div class="logo-cell"><img src="data:image/png;base64,{base64.b64encode(open(fp,"rb").read()).decode()}" alt="{name}" loading="lazy"></div>'
        return f'<div class="logo-cell"><span>{name.replace("&","&amp;")}</span></div>'
    d['client_cells'] = ''.join(cell(fn, n).replace('class="logo-cell', 'class="logo-cell xtra', 1) if i >= 18 else cell(fn, n) for i, (fn, n) in enumerate(CLIENT_FILES))
    d['cl_more'] = L['cl_more'].format(n=len(CLIENT_FILES))
    li = 'https://www.linkedin.com/company/beon-digital-transformation-partners/'
    nt, np_, nb = L['news_one']
    d['news_cards'] = (f'<a class="news-card news-one" href="{li}" target="_blank" rel="noopener" title="BeOn - Tomorrow&#39;s Growth. Today">'
        f'<span class="li-big">in</span><span><span class="news-meta">BeOn - Tomorrow&#39;s Growth. Today · LinkedIn</span><h3>{nt}</h3><p>{np_}</p></span>'
        f'<span class="btn btn-p">{nb}</span></a>')
    d['ai_cards'] = ''.join(
        f'<details class="ai-card"{" open" if i==0 else ""} name="ai-areas"><summary><span class="num">0{i+1}</span><h3>{t}<span class="en">{en}</span></h3></summary>'
        f'<div class="ai-body"><p class="why"><b>{L["lbl_why"]}</b>{L["ai_why"][i]}</p><p>{w}</p><p class="val"><b>{L["lbl_what"]}</b>{v}</p></div></details>'
        for i, (t, en, w, v) in enumerate(L['ai_areas']))
    d['ai_vs'] = (f'<div class="vh"><span>{L["vs_h1"]}</span><span>{L["vs_h2"]}</span></div>' +
        ''.join(f'<div class="vr"><span><i class="ic no" aria-hidden="true">✕</i>{a}</span><span><i class="ic ok" aria-hidden="true">✓</i>{b}</span></div>' for a, b in L['ai_vs']))
    d['dcw_tags'] = tags(L['dcw_tag_list'])
    d['ai_foot'] = ''.join(f'<li><a href="#ai">{t}</a></li>' for t, *_ in L['ai_areas'])
    d['videos_js'] = ',\n'.join('  ' + json.dumps(v, ensure_ascii=False) for v in L['videos']) + \
        ",\n  // { type:'youtube', id:'ID_DE_YOUTUBE', title:'PeS - Perfect eStores Demo', meta:'Demo · BeOn', desc:'' },\n  // { type:'mp4', src:'videos/caso.mp4', poster:'videos/caso.jpg', title:'...', meta:'...', desc:'' },"
    compose_v2(L, d)
    d['js_strings'] = json.dumps(L['js'], ensure_ascii=False)
    html = re.sub(r'\{\{img:(\w+)\}\}', lambda m: IMGS[m.group(1)], tpl)
    def rep(m):
        k = m.group(1)
        if k not in d: raise KeyError(k)
        return d[k]
    html = re.sub(r'\{\{(\w+)\}\}', rep, html)
    open(out, 'w', encoding='utf-8').write(html)
    print(out, len(html) // 1024, 'KB')

build(EN, os.path.join(OUT, 'beon-en.html'))
build(ES, os.path.join(OUT, 'beon-es.html'))
