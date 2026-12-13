"""UC Discovery Studio · Part 1 aggregate workspace."""
import textwrap
from html import escape
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import submission as d

st.set_page_config(page_title="UC Discovery Studio",layout="wide",initial_sidebar_state="auto")
teal,blue,rust,navy,grey="#087F75","#2563EB","#B45309","#172B4D","#CBD5E1"
st.html("""<style>
html,body,p,input,button{font-family:Inter,"Segoe UI",sans-serif}
.stMainBlockContainer{padding:3.6rem 2.4rem 3rem;max-width:1660px}
h1,h2,h3{color:#172B4D;letter-spacing:-.025em}
h1{font-size:32px!important;padding:0!important}h2{font-size:23px!important;padding:.55rem 0 .15rem!important}
h3{font-size:17px!important;padding:.2rem 0!important}
[data-testid=stSidebar]{background:#14283F;min-width:260px}
[data-testid=stSidebar] p,[data-testid=stSidebar] h3,[data-testid=stSidebar] button{color:white}
[data-testid=stSidebar] button{background:transparent;border:0;justify-content:flex-start}
[data-testid=stSidebar] button:hover,[data-testid=stSidebar] button[kind=primary]{background:#087F75}
[data-testid=stSidebar] .stVerticalBlock{gap:.27rem}
[data-testid=stSidebar] small{color:#B7CBDD;display:block;margin:1.25rem 0 .4rem;letter-spacing:.12em}
.brand{font-weight:700;color:white;font-size:21px;letter-spacing:-.5px}
.subtitle{color:#CCDAE8;font-size:14px;margin-top:.4rem}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(180px,100%),1fr));gap:12px}
.tile,[data-testid=stVerticalBlockBorderWrapper]{background:white;border:1px solid #E2E8F0;border-radius:12px}
.tile{padding:16px;color:#334155;font-size:15px}
.tile b{display:block;min-height:2.6em;color:#172B4D;font-size:16px;line-height:1.3}
.tile strong{display:block;font-size:34px;color:#172B4D;letter-spacing:-1px}
.tile small{display:block;color:#53647B;font-size:13px;margin-top:6px}
.chip{display:inline-block;background:#E7F5F2;color:#08665E;padding:5px 10px;border-radius:7px;font-size:13px;font-weight:600;margin:0 6px 5px 0}
.flow{display:flex;flex-wrap:wrap;gap:8px;align-items:stretch}
.flow div{flex:1 1 108px;background:white;padding:12px;border-radius:8px;border:1px solid #E2E8F0;font-size:14px}
.flow b{display:block;color:#087F75;margin-bottom:6px}
.stTabs [role=tablist]{gap:1rem;overflow-x:auto}
.stTabs [role=tab] p{font-size:14px}
@media(max-width:900px){.stMainBlockContainer{padding:4rem 1rem}}
[data-testid=stSidebarUserContent]{padding:0 0 .5rem}
[data-testid=stSidebar] .stVerticalBlock{gap:.12rem}
[data-testid=stSidebar] small{font-size:11px;margin:.58rem 0 .18rem;letter-spacing:.09em}
[data-testid=stSidebar] button{min-height:33px;padding:.26rem .5rem}
[data-testid=stSidebar] button>div{justify-content:flex-start;width:100%}
[data-testid=stSidebar] button p{font-size:14px;text-align:left;line-height:1.25}
[data-testid=stSidebar] button svg{fill:white}
.stMainBlockContainer{padding-top:3.25rem}
.stMain .stVerticalBlock{gap:.78rem}
.stMain [data-testid=stVerticalBlockBorderWrapper],.stMain [data-testid=stVerticalBlock][style*="border:"]{background:white;border-color:#E2E8F0!important}
.tile{padding:.85rem 1rem}.tile small{margin-top:2px}
.jump{display:flex;gap:8px;flex-wrap:wrap}
.jump a{background:white;border:1px solid #E2E8F0;color:#172B4D;padding:5px 12px;border-radius:20px;text-decoration:none;font-size:14px}
.jump a:hover{background:#E7F5F2}
.finding{background:white;border-left:3px solid #087F75;padding:10px 14px;border-radius:6px;font-size:15px}
.finding span{color:#53647B;font-size:14px}
@media(max-width:700px){
.stMainBlockContainer{padding:4rem 1rem 2rem}
h1{font-size:26px!important}
.tiles{grid-template-columns:repeat(2,minmax(0,1fr))}
.tile{padding:10px}.tile b{font-size:14px}.tile strong{font-size:28px}
.stMain [data-testid=stPlotlyChart]{overflow-x:auto;max-width:100%}
.stMain [data-testid=stPlotlyChart] .js-plotly-plot{min-width:480px}
.matrix-scroll{overflow-x:auto;width:100%}.matrix-scroll .comparison{min-width:700px}
}
</style>""")
pages=["Overview","Discovery Questions","Customer Insights","Opportunity Explorer","Evidence Explorer","Ask AI","Human-AI Validation","Evidence Log","Customer Expectations & Needs","Retention Intelligence","Service & Category Analysis","Compare Opportunities","Methodology & Limitations"]
icons=["dashboard","quiz","groups","target","database","forum","verified","history","lightbulb","repeat","grid_view","compare_arrows","menu_book"]
groups={"DISCOVERY":[0,1,2,8,9,10],"OPPORTUNITY INTELLIGENCE":[3,11,4],"AI INTELLIGENCE":[5,6],"DOCUMENTATION":[7,12]}

ss=st.session_state
ss.setdefault("page",0)
ss.setdefault("filters",{})
ss.setdefault("question",0)
ss.setdefault("op",0)
ss.setdefault("chat",[])
n=d.n
a=d.audit
c=d.charts
ops=d.ops
names=[o.name for o in ops]

def go_to(page,**state):
    if page==3 and "view" in state:
        ss.workspace=state["view"]
    ss.update(page=page,**state)

def link(label,page,key,**state):
    st.button(label,key=key,on_click=go_to,args=(page,),kwargs=state,icon=":material/arrow_forward:",width="stretch")

with st.sidebar:
    st.html('<div class="brand">UC Discovery Studio</div><div class="subtitle">AI-Powered Product Discovery Intelligence</div>')
    for group,indices in groups.items():
        st.html(f"<small>{group}</small>")
        for i in indices:
            active=ss.page==i
            st.button(pages[i],key=f"nav{i}",icon=f":material/{icons[i]}:",type="primary" if active else "secondary",width="stretch",on_click=go_to,args=(i,))
    st.html('<div class="subtitle">Part 1 &nbsp; / &nbsp; 8 December 2026</div>')

def tiles(*items):
    st.html('<div class="tiles">'+''.join(f'<div class="tile"><b>{escape(title)}</b><strong>{escape(str(value))}</strong><small>{escape(note)}</small></div>' for title,value,note in items)+'</div>')

def flow(items):
    st.html('<div class="flow">'+''.join(f'<div><b>{i:02} →</b>{escape(t)}</div>' for i,t in enumerate(items,1))+'</div>')

def chips(items):
    st.html(''.join(f'<span class="chip">{escape(x)}</span>' for x in items))

def chart(fig,h=300):
    fig.update_layout(height=h,margin=dict(l=5,r=10,t=10,b=8),paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
                      font=dict(family="Segoe UI, sans-serif",size=14,color=navy),showlegend=False,
                      hoverlabel=dict(bgcolor="white",font_color=navy))
    ss.seq+=1
    st.plotly_chart(fig,key=f"plot{ss.page}_{ss.seq}",config={"displayModeBar":False},theme=None,width="stretch")

ss.seq=0

def reset():
    ss.filters={}
    for k in d.fields:
        ss.pop("pick_"+k,None)

def select(field,col):
    key="pick_"+field
    label=col.selectbox(d.fields[field],["All",*c[field]],index=["All",*c[field]].index(ss.filters.get(field,"All")),key=key)
    if label=="All":
        ss.filters.pop(field,None)
    else:
        ss.filters[field]=label

def controls():
    with st.expander("Chart highlights & evidence filters",expanded=bool(ss.filters)):
        for f,col in zip([d.category,d.source,d.satisfaction],st.columns(3)):
            select(f,col)
        if st.checkbox("Advanced highlights",value=any(k not in [d.category,d.source,d.satisfaction] for k in ss.filters)):
            cols=st.columns(3)
            for i,f in enumerate(k for k in d.fields if k not in [d.category,d.source,d.satisfaction]):
                select(f,cols[i%3])
        st.button("Reset filters",on_click=reset)
        st.caption("Highlights apply independently to matching charts and the evidence index. Only category × pain point supports a joint view. Headlines and opportunity counts always use their stated scope.")
    chips([d.scope]+[f"{d.fields[k]} · {v} ({c[k][v]}/{n})" for k,v in ss.filters.items()])

def bars(field,color=teal,maximum=None):
    rows=sorted(((v,k) for k,v in c[field].items() if k!="Unknown"))
    if not rows:
        st.info("Only Unknown is published for this field.")
        return
    vals,labels=zip(*rows)
    pick=ss.filters.get(field) if ss.page!=0 else None
    fig=go.Figure(go.Bar(y=labels,x=vals,orientation="h",text=[f"{v} · {v/n:.1%}" for v in vals],textposition="outside",cliponaxis=False,
        marker_color=[color if not pick or k==pick else grey for k in labels],hovertemplate="%{y}<br>%{text}<extra></extra>"))
    fig.update_yaxes(automargin=True,tickvals=labels,ticktext=["<br>".join(textwrap.wrap(("▸ " if k==pick else "")+k,19)) for k in labels])
    fig.update_xaxes(visible=False,range=[0,(maximum or max(vals))*1.52])
    chart(fig,max(105,len(rows)*49+20))
    st.caption(f"{d.fields[field]} · % of {n} including Unknown. Only published labels shown. Tags may overlap.")

def coverage(field):
    count=d.known(field)
    if count is None:
        st.caption("Unknown count unavailable. Omitted values may be withheld.")
        return
    st.progress(count/n,text=f"{d.fields[field]} · {d.stat(count)} specified · {n-count} Unknown")

def ring(count,base,label):
    fig=go.Figure(go.Pie(values=[count,base-count],labels=[label,"Remaining"],hole=.8,sort=False,marker_colors=[teal,"#DFE7EE"],textinfo="none",hovertemplate="%{label} · %{value}<extra></extra>"))
    fig.add_annotation(text=f"<b>{count/base:.1%}</b><br>{label}",showarrow=False)
    chart(fig,158)

def sources():
    st.header("Source intelligence")
    labels=list(c[d.source])
    active=list(c[d.source].values())
    mapped=[d.complaints if k=="ConsumerComplaints.in" else d.mapped-d.complaints for k in labels]
    left,right=st.columns(2)
    with left:
        st.subheader("Active evidence mix")
        chart(go.Figure(go.Treemap(labels=labels,parents=[""]*len(labels),values=active,
            marker_colors=[navy if k=="ConsumerComplaints.in" else teal for k in labels],
            texttemplate="%{label}<br>%{value} · %{percentRoot:.1%}",textfont_color="white")),195)
    with right:
        st.subheader("Collected and active records")
        fig=go.Figure()
        for label,values,color in [("Mapped",mapped,blue),("Active",active,teal)]:
            fig.add_bar(y=["Complaint platform" if k=="ConsumerComplaints.in" else k for k in labels],
                        x=values,orientation="h",name=label,marker_color=color,text=[f"{label} {v:,}" for v in values],
                        textposition="outside",cliponaxis=False,hovertemplate="%{y} · %{text}<extra></extra>")
        fig.update_xaxes(visible=False,range=[0,max(mapped)*1.5])
        fig.update_yaxes(automargin=True)
        chart(fig,195)
    st.dataframe(pd.DataFrame({"Source":labels,"Mapped inventory":mapped,"Active":active,
                               "Share of active":[f"{v/n:.1%}" for v in active]}),hide_index=True,height="content")
    st.caption("All 201 complaints were matched across studies. Of 101 previously eligible, 92 remained and 9 fell outside scope. The broader screen included 75 previously country-unconfirmed records, giving 167 active complaints.")
    st.caption("Twelve source labels were verified privately. Small source cells and complementary counts require grouped publication. See the Evidence Log for the reconciliation.")
    st.write("Complaint feedback may overstate friction. Check whether support problems recur beyond complaint channels before generalising.")

def experience():
    st.header("Customer experience intelligence")
    # Align only matching concepts. Absent tags are omitted, never imputed.
    pairs=[("Support","Poor support",None),("Service quality","Poor quality","Quality"),
           ("Price","High price",None),("Trust","Lack of trust","Trust"),("Delays","Delays",None),
           ("Cancellation","Cancellation",None),("Availability","Unavailability",None),("Convenience",None,"Convenience")]
    fig=go.Figure()
    for i,field,sign,color,title in [(1,d.pain,-1,rust,"Reported friction"),(2,d.positive,1,teal,"Positive signal")]:
        rows=[(pair[0],pair[i],c[field][pair[i]]) for pair in pairs if pair[i]]
        fig.add_bar(y=[x for x,k,v in rows],x=[sign*v for x,k,v in rows],orientation="h",name=title,
            marker_color=[color if ss.page==0 or ss.filters.get(field,k)==k else grey for x,k,v in rows],
            text=[f"{v} · {v/n:.1%}" for x,k,v in rows],textposition="outside",cliponaxis=False,
            customdata=[k for x,k,v in rows],hovertemplate="%{customdata} · %{text}<extra>"+title+"</extra>")
    fig.update_layout(barmode="relative",bargap=.28)
    fig.update_yaxes(categoryorder="array",categoryarray=[x[0] for x in reversed(pairs)],automargin=True)
    limit=max(max(abs(v) for v in trace.x) for trace in fig.data)*1.54
    fig.update_xaxes(range=[-limit,limit],showticklabels=False,showgrid=False,zeroline=True,zerolinecolor=navy)
    st.markdown("**← Reported friction** &nbsp; · &nbsp; **Positive experience →**")
    chart(fig,315)
    left,right=st.columns(2)
    with left: coverage(d.pain)
    with right: coverage(d.positive)
    st.caption(f"Each side uses {n} records including Unknown. Blank sides have no published counterpart. Tags can overlap. Direction indicates sentiment.")
    st.write("Quality is both a strength and a concern. Investigate service consistency and support recovery before attributing repeat choice to either.")

def needs():
    st.header("Expectations & unmet needs",anchor="expectations-and-unmet-needs")
    left,right=st.columns(2)
    with left:
        labels=sorted((k for k in c[d.expect] if k!="Unknown"),key=c[d.expect].get)
        fig=go.Figure()
        pick=ss.filters.get(d.expect) if ss.page!=0 else None
        for k in labels:
            count=c[d.expect][k]
            color=teal if not pick or pick==k else "#64748B"
            fig.add_scatter(x=[0,count],y=[k,k],mode="lines+markers+text",line=dict(color=color,width=3),
                marker=dict(size=[0,14]),text=["",f"{count} · {count/n:.1%}"],textposition="middle right",
                hovertemplate=["<extra></extra>",f"{k} · {count} of {n}<extra></extra>"])
        fig.update_yaxes(automargin=True)
        fig.update_xaxes(visible=False,range=[0,max(c[d.expect].values())*1.67])
        chart(fig,240)
        st.caption(f"Expectation tags · % of {n} including Unknown. Tags may overlap.")
        coverage(d.expect)
    with right:
        tiles(*[(k,c[d.expect][k],f"{c[d.expect][k]/n:.1%} of active records") for k in ("Reliability","Transparency")])
        st.markdown("**Possible needs · analyst interpretation**")
        st.write("Appointment certainty means confidence in arrival. Tracking means knowing the visit status. Availability means finding a suitable time. Guidance means choosing the right service. Clear inclusions explain what the booking covers.")
        st.caption(f"Service matching has {ops[5].count} curated examples. Narrative match counts are unavailable. Expectations do not establish unmet demand.")

def behaviour():
    st.header("Customer behaviour evidence")
    left,right=st.columns([1,3])
    with left:
        ring(d.known(d.repeat),n,"Repeat coverage")
    with right:
        tiles(("Reported returners",c[d.repeat]["Returner"],f"{c[d.repeat]['Unknown']} Unknown out of {n}"),("Provider signals",d.known(d.alt),f"{c[d.alt]['Local vendor']} local vendor tags · {c[d.alt]['Unknown']} Unknown"))
        st.caption("Reported return has no verified 90-day window. Alternative labels cover consideration, intent and recommendations. Switching and joint repeat counts cannot be isolated.")

def heatmap():
    st.subheader("Service category × pain point")
    cats=[k for k in c[d.category] if any(x==k for x,y in d.cells)]
    pains=[k for k in c[d.pain] if k!="Unknown"]
    cat=ss.filters.get(d.category)
    pain=ss.filters.get(d.pain)
    if cat: cats=[cat]
    if pain: pains=[pain]
    if not any((x,y) in d.cells for x in cats for y in pains):
        st.info("This cut has no published band.")
        return
    matrix=[[d.cells.get((x,y)) for y in pains] for x in cats]
    fig=go.Figure(go.Heatmap(z=matrix,x=["<br>".join(textwrap.wrap(k,15,break_long_words=False)) for k in pains],y=["<br>".join(textwrap.wrap(k,18))+f"<br>n={c[d.category][k]}" for k in cats],
        zmin=0,zmax=4,colorscale=[[0,"#E7F5F2"],[1,teal]],showscale=False,xgap=3,ygap=3,
        text=[[d.bands[v] if v is not None else "Withheld" for v in row] for row in matrix],texttemplate="%{text}",textfont_size=12,
        hovertemplate="%{y}<br>%{x} · %{text}<extra></extra>"))
    fig.update_xaxes(side="top",automargin=True)
    fig.update_yaxes(automargin=True)
    chart(fig,100+len(cats)*68)
    st.caption("Bands show shares within each category. Withheld cells have no published band. The lowest band includes zero. Small samples can shift bands quickly. Source · heatmap.")
    coverage(d.category)

def matrix():
    rows=[]
    for f in list(d.fields)+["City","Household type","Acquisition channel","Booking timing","Customer type"]:
        k=d.known(f) if f in c else None
        rows.append([d.fields.get(f,f),n,str(k) if k is not None else "Unavailable",str(n-k) if k is not None else "Unavailable",f"{k/n:.1%}" if k is not None else "Unavailable"])
    st.dataframe(pd.DataFrame(rows,columns=["Field","Scope","Specified","Unknown","Coverage"]),hide_index=True,height=390)
    st.caption("Specified means total minus a published Unknown count. Unavailable values cannot be reconstructed from partial distributions.")

def validation_summary():
    tiles(("Informative agreement",f"{d.info/d.base:.1%}",f"{d.info} of {d.base} informative non-metadata fields"),
          ("Raw exact",f"{d.raw/a['comparisons']:.1%}",f"{d.raw}/{a['comparisons']} · historical log"),
          ("Normalized",f"{a['normalized_matches']/a['comparisons']:.1%}",f"{a['normalized_matches']}/{a['comparisons']} comparisons"),
          ("Disagreements",a["disagreements"],f"{a['joint_unknown']} jointly Unknown fields"))
    st.caption("Agreement on the golden set describes label consistency. It cannot establish corpus accuracy or predict repeat booking.")

def pipeline():
    st.header("Research pipeline")
    left,right=st.columns(2)
    with left:
        fig=go.Figure(go.Funnel(y=["Collected & mapped","Active evidence"],x=[d.mapped,n],textinfo="value",
            marker_color=[navy,teal],textfont_color="white",connector_fillcolor="#D4E4EE"))
        fig.update_yaxes(automargin=True)
        chart(fig,150)
    with right:
        st.subheader("Cleaning, relevance screening, AI classification and tagging")
        fig=go.Figure()
        for label,value,color in [("Retained",n,teal),("Excluded or held",d.mapped-n,navy)]:
            fig.add_bar(x=[value],y=["Inventory"],orientation="h",marker_color=color,text=[f"{label} · {value:,} ({value/d.mapped:.1%})"],
                        textposition="inside",insidetextanchor="middle",textfont_color="white",hovertemplate="%{text}<extra></extra>")
        fig.update_layout(barmode="stack")
        fig.update_xaxes(visible=False,range=[0,d.mapped])
        fig.update_yaxes(visible=False)
        chart(fig,75)
    st.caption("Multiple research sources · Only the first and last stage totals are published. Records can refer to the same customer.")

def category_context(o):
    values=[f"{cat} (n={c[d.category][cat]}) · {d.bands[v]}" for (cat,p),v in d.cells.items() if p==o.label]
    return " / ".join(values) or "Unavailable"

def bubbles(rows):
    # Pack by descending diameter into balanced rows. Distances carry no analytical meaning.
    eligible=[o for o in rows if o.field in (d.pain,d.expect,d.alt)]
    if not eligible:
        st.info("No comparable record counts in this selection. See the evidence table below.")
        return
    lanes=[[] for _ in range(2 if len(eligible)>5 else 1)]
    widths=[0.0]*len(lanes)
    for o in sorted(eligible,key=lambda o:-o.count):
        lane=widths.index(min(widths))
        radius=o.count**.5
        lanes[lane].append((o,radius))
        widths[lane]+=2*radius+1.4
    colors={d.pain:rust,d.expect:teal,d.alt:blue}
    short={"Poor support":"Support","Poor quality":"Quality","High price":"Price","Lack of trust":"Trust","Specified":"Providers","Unavailability":"Access","Lasting resolution":"Durability"}
    fig=go.Figure()
    width=max(max(widths),96)
    height=0
    for lane,total in zip(lanes,widths):
        max_r=max(r for o,r in lane)
        x=(width-total)/2+.7
        y=height+max_r+1
        for o,r in lane:
            x+=r
            fig.add_shape(type="circle",x0=x-r,x1=x+r,y0=y-r,y1=y+r,fillcolor=colors[o.field],line_width=0,layer="below")
            code={d.expect:"E",d.pain:"P",d.alt:"A"}[o.field]
            fig.add_scatter(x=[x],y=[y],mode="markers+text",marker=dict(size=55,opacity=0),
                text=[f"{short.get(o.label,o.label)}<br><b>{code} · {o.count}</b>"],textfont=dict(color="white",size=14),
                hovertemplate=f"{o.name}<br>{o.kind} · {o.measure}<extra></extra>")
            x+=r+1.4
        height+=2*max_r+2
    fig.update_xaxes(range=[0,width],visible=False,constrain="domain",fixedrange=True)
    fig.update_yaxes(range=[0,height],visible=False,scaleanchor="x",scaleratio=1,constrain="domain",fixedrange=True)
    st.caption("E · Expectation     /     P · Pain point     /     A · Alternative provider signal. Access refers to unavailability.")
    chart(fig,400 if len(lanes)==2 else 240)
    st.caption(f"Area represents tag count among {n} active records. Hover for type and coverage. Position has no meaning. Curated selections and missing measures appear only in the table.")

def landscape(compact=False):
    key="short" if compact else "full"
    kinds=list(dict.fromkeys(o.kind for o in ops))
    left,right=st.columns([2,1],vertical_alignment="bottom")
    selected=left.multiselect("Signal types",kinds,key=key+"kind",placeholder="All signal types")
    ordered=right.toggle("Sort within signal types",key=key+"sort")
    rows=[o for k in kinds if not selected or k in selected for o in sorted([o for o in ops if o.kind==k],key=lambda o:-(o.count or 0) if ordered else 0)]
    bubbles(rows)
    data=pd.DataFrame([[o.kind,o.name,o.measure,o.strength,o.control.split(" · ")[0]] for o in rows],columns=["Type","Opportunity","Published support","Evidence","Control hypothesis"])
    st.dataframe(data,hide_index=True,height="content",width="stretch",column_config={"Published support":st.column_config.TextColumn(width=190)})
    st.caption("Counts can overlap and do not measure commercial reach. Evidence strength and product control are analyst judgments.")
    if rows:
        choice=st.selectbox("Inspect opportunity",[o.name for o in rows],key=key+"choice")
        candidate=ops[names.index(choice)]
        st.write("Repeat hypothesis · "+candidate.pathway)
        st.caption("Product control · "+candidate.control)
        link("Explore supporting evidence",3,key+"route",op=names.index(choice),view="Opportunity Explorer")
    if not compact:
        st.caption(d.rubric)

        with st.expander("Historical analyst assessments · separate from tag counts"):
            st.caption("Nine frozen discovery hypotheses. The historical score omits the unmeasured frequency weight. Original weights were retention 25, evidence 20, value 15, control 15, severity 10 and feasibility 5, normalized over 90.")
            st.dataframe(pd.DataFrame(d.bundle["opportunities"])[["opportunity","control","relevance","score","boundary"]],hide_index=True)
            data=pd.read_csv(d.path.with_name("opportunity_sensitivity.csv"))
            data["Hypothesis"]=data.opportunity_id.map(dict(zip(["O01","O06","O03","O02","O09","O04","O05","O08","O07"],d.history)))
            st.dataframe(data[["Hypothesis","scenario","weights","score","rank"]],hide_index=True)

def detail(o):
    st.subheader(o.name)
    chips([o.kind,o.measure,o.strength])
    st.write(o.problem)
    st.caption(f"{o.opportunity_id} · Mapping · studio_aggregates.json → "+o.reference)
    st.subheader("Related signals across the full evidence base")
    for field,stat in o.context.items():
        st.write(d.fields[field]+" · "+stat)
    st.caption("Analyst-selected context. These counts do not describe a shared set of records. Support by source and linked return behaviour are unavailable.")
    cat=ss.filters.get(d.category)
    if cat:
        st.write(f"{cat} · n={c[d.category][cat]} · {o.category_bands.get(cat,'No published band')}")
    st.markdown("**Potential 90-day pathway** · "+o.pathway)
    st.markdown("**Product control hypothesis** · "+o.control)
    st.markdown("**Alternative interpretation** · "+o.counter)
    st.caption("Historical boundary · "+o.boundary)
    related=[x.name for x in ops if x!=o and len(set(x.questions)&set(o.questions))>=2]
    if related:
        st.caption("Related by shared research questions only / "+", ".join(related))
    if o.field==d.pain:
        st.write("Category context · "+category_context(o))
    if o.name=="Availability visibility":
        st.caption("Unavailability is a proxy for friction. It does not measure a lack of visibility.")
    st.caption(d.limits)

def opportunities():
    views=["Opportunity Landscape","Opportunity Explorer","Opportunity Relationships"]
    v=st.radio("Workspace",views,horizontal=True,label_visibility="collapsed",key="workspace")
    if v==views[0]:
        landscape()
    elif v==views[1]:
        name=st.selectbox("Opportunity",names,index=ss.op,key="selected_op")
        ss.op=names.index(name)
        o=ops[ss.op]
        detail(o)
        link("Open evidence index",4,"oplink",focus=name)
        st.subheader("Related research questions")
        for k in o.questions:
            link(d.questions[k-1].title,1,"related"+str(k),question=k-1)
        st.caption(d.rubric)


    else:
        st.subheader("Relationships to investigate")
        st.caption("Analyst hypotheses only. No linked record IDs are available for shared or unique evidence counts.")
        for i,j,reason in [(0,4,"Does confidence in arrival shape perceived reliability?"),(2,7,"Could clearer charges strengthen trust?"),(5,10,"Could guidance make unfamiliar services easier to recognise?"),(8,9,"Does uncertainty about timing lead to other providers?"),(3,9,"Does inconsistent quality affect future consideration?")]:
            with st.container(border=True):
                st.markdown(f"**{names[i]} ↔ {names[j]}**")
                st.write(reason)
                st.caption(ops[i].measure+"  •  "+ops[j].measure+" · Separate signals")
        st.write("To test these links, compare independently coded signals within the same eligible records and protect small groups.")

def compare(compact=False):
    chosen=st.multiselect("Compare two to four opportunities",names,default=[names[0],names[2]],max_selections=4,key="overview_compare" if compact else "compare")
    if len(chosen)<2:
        st.info("Choose at least two opportunities.")
        return
    selected=[ops[names.index(x)] for x in chosen]
    dimensions=[
        ("Signal",lambda o:o.kind),
        ("Published support",lambda o:o.measure),
        ("Customer need",lambda o:o.problem),
        ("90-day hypothesis",lambda o:o.pathway),
        ("Product control · analyst",lambda o:o.control),
        ("Evidence · analyst",lambda o:o.strength),
        ("Counterpoint",lambda o:o.counter)]
    if not compact:
        dimensions.extend([("Mapping",lambda o:o.reference),("Category bands",category_context),
                           ("Related signals · full corpus",lambda o:" / ".join(o.context.values()))])
    header="".join(f"<th>{escape(o.name)}</th>" for o in selected)
    body="".join("<tr><th>"+key+"</th>"+"".join(f"<td>{escape(get(o))}</td>" for o in selected)+"</tr>" for key,get in dimensions)
    st.html(f"""<style>.comparison{{table-layout:fixed;width:100%;font-size:15px;background:white;color:#334155}}
        .comparison th,.comparison td{{text-align:left;vertical-align:top;padding:10px;overflow-wrap:anywhere;border:1px solid #E2E8F0}}
        .comparison th{{color:#172B4D;background:#E7F5F2}}.comparison th:first-child{{width:16%}}</style>
        <div class="matrix-scroll"><table class="comparison"><thead><tr><th>Dimension</th>{header}</tr></thead><tbody>{body}</tbody></table></div>""")
    for col,o in zip(st.columns(len(selected)),selected):
        with col: link("Inspect "+o.name,4,"compare_link"+o.opportunity_id,focus=o.name)
    st.caption("Compare counts within a signal type. Curated support has no coverage rate. Source breadth, satisfaction, return intention, actual repeat and record overlap cannot be compared.")
    if not compact:
        st.caption(d.rubric)
        supported=[o for o in selected if o.category_bands]
        if supported:
            st.subheader("Published category bands")
            cat=ss.filters.get(d.category)
            cats=[cat] if cat else list(dict.fromkeys(k for o in supported for k in o.category_bands))
            st.dataframe(pd.DataFrame([{"Category":k,"Records":c[d.category][k],**{o.label:o.category_bands.get(k,"Unavailable") for o in supported}} for k in cats]),hide_index=True)
            st.caption("Shares use each service category as denominator. Only published pain-point bands are available. Small groups make comparisons unstable.")

def question_index():
    for i,q in enumerate(d.questions):
        with st.container(border=True):
            left,right=st.columns([4,1],vertical_alignment="center")
            with left:
                st.markdown(f"**{i+1}. {q.title}**")
                st.write(q.answer)
                st.caption(d.fact(*q.evidence[0])+" · "+q.limit)
            with right:
                chips([q.strength])
                link("Explore",1,f"q{i}",question=i)

def answer(q):
    st.write(q.answer)
    for field,label in q.evidence:
        st.markdown(f"**{d.fields[field]}** · {d.fact(field,label)}")
    st.caption("Source · studio_aggregates.json → Broad → "+", ".join(dict.fromkeys(f for f,k in q.evidence)))
    st.write(q.limit)

def discovery():
    left,right=st.columns([1,1.24])
    with left:
        st.subheader("Question index")
        for i,q in enumerate(d.questions):
            st.button(f"{i+1}. {q.title}",key=f"open{i}",type="primary" if i==ss.question else "secondary",width="stretch",on_click=go_to,args=(1,),kwargs={"question":i})
    with right:
        q=d.questions[ss.question]
        o=ops[q.candidate]
        with st.container(border=True):
            chips([f"Q{ss.question+1}",q.strength])
            st.subheader(q.title)
            answer(q)
            f=q.evidence[0][0]
            if f==d.repeat:
                ring(d.known(f),n,"Specified")
            elif f!=d.category:
                bars(f)
            coverage(f)
            st.markdown("**Opportunity hypothesis · "+o.name+"**")
            st.write(o.pathway)
            st.markdown("**Counterpoint** · "+o.counter)
            st.caption("Historical boundary · "+o.boundary)
            link("Inspect opportunity",3,"questionop",op=q.candidate,view="Opportunity Explorer")
            link("Browse question evidence",4,"questionevidence",qfocus=ss.question+1)
    if ss.question==6:
        heatmap()
        matrix()
    st.caption("Question coverage · Stronger directional indicates several directly relevant published tags. Limited means a partial answer. Insufficient means the required comparison is missing. These are analyst judgments.")
    st.caption(f"Across sources · {c[d.source]['ConsumerComplaints.in']} complaint-platform records and {c[d.source]['Other sources']} others. {d.limits}")

def overview():
    st.caption(d.scope+" · 8 December 2026 · Full research inventory")
    tiles(("Collected & Mapped Records",f"{d.mapped:,}","Multiple research sources"),("Active Evidence Records",n,f"{n/d.mapped:.1%} retained"),("Golden-set Reviews",a["reviews"],f"{len(a['categories'])} fields per review"),("Informative Human-AI Field Agreement",f"{d.info/d.base:.1%}",f"{d.info} of {d.base} informative non-metadata field comparisons"))
    anchors=[("research-pipeline","Pipeline"),("source-intelligence","Sources"),("customer-experience-intelligence","Experience"),("expectations-and-unmet-needs","Needs"),("customer-behaviour-evidence","Behaviour"),("opportunity-landscape","Opportunities"),("question-coverage","Questions"),("validation","Validation")]
    st.html('<div class="jump">'+''.join(f'<a href="#{k}">{v}</a>' for k,v in anchors)+'</div>')

    st.header("Executive discovery findings")
    findings=[
        ("Support and quality lead reported friction",f"{ops[1].count} poor support · {ops[3].count} poor quality","Better resolution may restore confidence.",1),
        ("Reliability and transparency matter",f"{ops[0].count} reliability · {ops[2].count} transparency","Predictable terms may reduce hesitation.",0),
        ("Service choice can be difficult",f"{ops[5].count} curated examples · directional","Guidance may help customers choose.",5),
        ("Other providers enter consideration",f"{d.known(d.alt)} specified provider signals","Local options may compete for the next need.",9),
        ("Satisfaction may not secure preference",f"{c[d.satisfaction]['Satisfied']} satisfied · no linked outcomes","Future choice remains an open question.",3)]
    for i,(title,count,meaning,idx) in enumerate(findings):
        left,right=st.columns([5,1],vertical_alignment="center")
        with left:
            st.html(f'<div class="finding"><b>{escape(title)}</b> &nbsp; {escape(count)}<br><span>Hypothesis · {escape(meaning)}</span></div>')
        with right:
            link("Evidence",4,"finding"+str(i),focus=names[idx] if i!=4 else "All",fieldfocus="All" if i!=4 else d.satisfaction)
    st.caption("Separate labels can overlap. Neither provider switching nor qualifying repeat can be established.")

    pipeline()
    sources()
    experience()
    needs()
    st.header("Customer decision journey")
    flow(["Previous service completed","Evaluate quality, trust and support","New need arises · breakdown or routine care","Consider UC and alternatives","Evaluate scope, timing and cost","Choose a provider","Possible subsequent booking"])
    st.caption("Conceptual sequence. Neither transitions nor conversion rates are observed.")
    behaviour()
    st.header("Opportunity landscape")
    landscape(True)
    st.subheader("Opportunity comparison")
    compare(True)
    st.header("Question coverage")
    question_index()
    st.header("Validation")
    validation_summary()
    st.caption(f"{a['reviews']} reviews × {len(a['categories'])} fields. Jointly Unknown means both labels were missing. Informative agreement reduces the influence of shared missingness. Repeat detection remains untested.")
    link("Inspect AI validation",6,"auditlink")
    st.header("Discovery takeaways")
    st.write("Support and quality friction, reliability expectations and service selection uncertainty suggest areas to investigate. Alternative providers may compete for the next need. Sparse repeat evidence and source bias limit inference.")
    st.info("These opportunities may influence whether customers consider and select Urban Company for a subsequent genuine service requirement.")
    st.caption(d.objective)

def customers():
    link("Explore the eight discovery questions",1,"question_index")
    experience()
    for col,f in zip(st.columns(2),[d.satisfaction,"severity"]):
        with col:
            st.subheader(d.fields[f])
            bars(f,blue)
    st.caption("Satisfaction and severity are classified signals. Omitted cells remain withheld. Compare quality concerns with support needs before inferring a reason for repeat behaviour.")

def expectations():
    needs()
    left,right=st.columns(2)
    with left:
        st.subheader("What prompted the need?")
        bars(d.trigger,blue)
        coverage(d.trigger)
    with right:
        st.subheader("Where guidance could help")
        st.write(d.questions[1].answer)
        st.caption(d.questions[1].limit)
        link("Investigate service selection",3,"need_op",op=5,view="Opportunity Explorer")

def retention():
    behaviour()
    st.write(d.objective)
    left,right=st.columns(2)
    with left:
        st.subheader("Repeat patterns")
        bars(d.pattern)
        coverage(d.pattern)
        coverage(d.intent)
        st.caption(d.questions[3].limit)
    with right:
        st.subheader("Alternative providers")
        specified=d.known(d.alt)
        st.write(f"Local vendor · {d.stat(c[d.alt]['Local vendor'],specified)} of records with a specified provider signal.")
        st.caption(d.questions[4].answer+" "+d.questions[4].limit)
        st.write("Counterpoint · "+ops[9].counter)
        link("Explore provider preference",3,"altop",op=9,view="Opportunity Explorer")
    st.subheader("Behaviour segments")
    bars("behavior_segment",blue)

def segments():
    heatmap()
    st.write("Compare quality and support bands to investigate category-specific friction. Sample composition can also explain differences.")
    left,right=st.columns(2)
    with left: bars(d.category)
    with right:
        bars(d.source,blue)
        st.caption(d.questions[6].limit)
    st.subheader("Evidence coverage matrix")
    matrix()

def explorer():
    st.caption("Search public AI classifications and analyst summaries. Matching highlights narrow their own field only. Individual customer statements and paraphrases are restricted.")
    search=st.text_input("Search evidence",placeholder="Try quality, local vendor or reliability").strip().casefold()
    left,mid,right=st.columns([2,2,1])
    keys=["All",*d.fields]
    field=left.selectbox("Evidence field",keys,index=keys.index(ss.pop("fieldfocus","All")),format_func=lambda k:d.fields.get(k,k))
    choices=["All",*names]
    name=mid.selectbox("Opportunity",choices,index=choices.index(ss.pop("focus","All")))
    question=right.selectbox("Question",list(range(9)),index=ss.pop("qfocus",0),format_func=lambda k:f"Q{k}" if k else "All")
    rows=[]
    for f,labels in c.items():
        if field not in ("All",f): continue
        for label,value in labels.items():
            if f in ss.filters and label!=ss.filters[f]: continue
            related=[o for o in ops if o.field==f and (o.label==label or (o.label=="Specified" and label!="Unknown"))]
            qs=[i+1 for i,q in enumerate(d.questions) if (f,label) in q.evidence or any(i+1 in o.questions for o in related)]
            if name!="All" and name not in [o.name for o in related]: continue
            if question and question not in qs: continue
            row=[d.fields[f],label,d.stat(value),", ".join(o.name for o in related) or "Context only",", ".join(f"Q{i}" for i in qs) or "Context",f]
            if search in " ".join(row).casefold(): rows.append(row)
    if name!="All":
        o=ops[names.index(name)]
        if o.field=="curated" and field=="All" and (not question or question in o.questions):
            row=["Curated support",o.label,o.measure,o.name,", ".join(f"Q{i}" for i in o.questions),"opportunities"]
            if search in " ".join(row).casefold(): rows.append(row)
        detail(o)
        if o.field==d.alt: coverage(d.alt)
    st.subheader(f"{len(rows)} matching published labels")
    if rows:
        table=pd.DataFrame(rows,columns=["Field","Tag","Support","Opportunity hypothesis","Questions","Snapshot key"])
        st.dataframe(table.iloc[:,:5],hide_index=True,width="stretch")
        with st.expander("Trace a published label"):
            selected=st.selectbox("Field and label",list(range(len(rows))),format_func=lambda i:rows[i][0]+" / "+rows[i][1])
            item=rows[selected]
            st.write("studio_aggregates.json / "+("opportunities" if item[-1]=="opportunities" else "cohorts / Broad / charts / "+item[-1])+" / "+item[1])
            st.caption("Support / "+item[2]+"     Related questions / "+item[4])
    else:
        st.info("No matching published labels. Try a broader search or reset highlights.")
    st.caption("Source · studio_aggregates.json → Broad → charts, or opportunities for curated examples. Tags overlap. Counts are records, never unique customers. Individual source and category links are unavailable.")
    if field in ("All",d.pain,d.category): heatmap()

suggestions=["What are our strongest discovery findings?","What do customers expect after completing a booking?","What prevents customers from booking again?","Why might customers consider local providers?","Compare reliability and transparency.","Which unmet needs are most frequently documented?","Which opportunities appear across multiple categories?","What supports default-provider preference?","Which opportunities have weak supporting evidence?","What evidence contradicts our opportunity hypotheses?","What separates reported returners from non-returners?","Which research questions cannot be answered reliably?","Which opportunity areas could influence repeat bookings?"]

def ask():
    st.caption("ChatGPT assisted with research classification. This assistant uses deterministic retrieval from published evidence across the full active scope. It calls no live generative model. Chart highlights do not change answers.")
    with st.expander("Suggested questions",expanded=not ss.chat):
        for i,s in enumerate(suggestions):
            if st.button(s,key=f"ask{i}"): ss.chat.append(s)
    if st.button("Clear conversation"): ss.chat=[]
    prompt=st.chat_input("Ask about a finding, opportunity or evidence gap",max_chars=500)
    if prompt: ss.chat.append(prompt)
    for prompt in ss.chat:
        with st.chat_message("user"): st.text(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Checking published evidence…"):
                ids,selected=d.answer_for(prompt)
            query=prompt.casefold()
            if any(word in query for word in ("complaint platform","complaint records","101","167","source inventory","source mix")):
                st.write("ConsumerComplaints.in contributed 201 of 1,253 mapped records and 167 of 657 active records. Other sources contributed 1,052 mapped and 490 active records.")
                st.caption("Evidence Log · Of the earlier 101 eligible complaints, 92 remained. The broader study added 75 country-unconfirmed records. Source groups protect small cells.")
                continue
            if any(word in query for word in ("india","geograph","dataset","data scope","mapped records")):
                st.write(f"{d.mapped:,} Collected & Mapped Records yielded {d.scope}. "+d.geo)
                st.caption("Source: studio_aggregates.json / totals and Broad")
                continue
            if any(word in query for word in ("validation","golden set","agreement","accuracy")):
                validation_summary()
                st.caption("Source: studio_aggregates.json / audit and historical evidence log")
                continue
            if not ids and not selected:
                st.info("No supported answer in this aggregate index. Try a discovery question or compare reliability and transparency. Individual records and predicted outcomes are unavailable.")
                continue
            st.caption(d.scope+" · studio_aggregates.json")
            for i in ids:
                q=d.questions[i]
                st.markdown(f"**Q{i+1} · {q.title}**")
                answer(q)
                if i==6:
                    for o in ops:
                        if o.field==d.pain and category_context(o)!="Unavailable":
                            st.write(o.name+" · "+category_context(o))
                if q.candidate not in selected: selected.append(q.candidate)
            for i in selected:
                o=ops[i]
                st.markdown(f"**{o.name}** · {o.measure} · {o.strength}")
                st.write(o.problem+" Hypothesis · "+o.pathway)
                if o.count is None: st.caption("Related context only · "+" / ".join(o.context.values()))
                st.caption(f"{o.reference} · Counterpoint ({o.boundary}) · {o.counter}")
                if i==9 and "satisfied" in query: st.write(d.fact(d.satisfaction,"Satisfied")+". Satisfaction is unlinked to provider choice. Familiarity is a hypothesis only.")
                if i==9: st.write(d.fact(d.alt,"Local vendor")+". Motives and actual switching cannot be isolated.")
            st.caption(d.limits)

def disagreements():
    rows=[(r["category"],round((100-r["agreement_pct"])*a["reviews"]/100)) for r in a["categories"] if r["agreement_pct"]<100]
    st.table(pd.DataFrame(rows,columns=["Field","Normalized disagreements"]).set_index("Field"))
    st.caption("Date differences concern metadata. Disagreements in interpretive fields may reflect ambiguity or error. The Evidence Log lists the eight retrospective recommendations.")
    st.caption("The review assessments remain provisional. The three analyst corrections are documented separately in the Evidence Log.")

def blind_validation_method():
    st.markdown("**Researcher-confirmed workflow**")
    st.write("A human-led blind validation exercise was conducted on 20 reviews. The project researcher independently completed the manual classification questionnaire without consulting the separately frozen AI predictions. The completed manual classifications were subsequently compared against the AI classifications.")
    st.caption("The researcher confirms completing the questionnaire independently and uploading the completed manual export for comparison. The original questionnaire, completed manual export, separately frozen predictions and file chronology support this account.")


def validation():
    v=st.radio("Audit",["Validation Overview","Golden Set","Disagreement Analysis"],horizontal=True,label_visibility="collapsed")
    if v=="Validation Overview":
        validation_summary()
        left,right=st.columns([1,2])
        with left: ring(d.info,d.base,"Informative")
        with right:
            st.write("Raw agreement requires identical labels. Normalization standardizes dates and compares controlled multi-label fields as unordered sets. Descriptive fields require exact matches.")
            st.write(f"Both labels were Unknown in {a['joint_unknown']} comparisons. Informative agreement focuses on substantive non-metadata fields so shared missingness does not dominate.")
        blind_validation_method()
        st.warning("One human annotator assessed 20 reviews. Both sides recorded Unknown in 202 of 320 comparisons (63.1%), including every return-status, repeat-pattern and return-driver label. Positive repeat detection remains untested. Classification agreement does not measure retention prediction accuracy.")
    elif v=="Golden Set":
        st.write(f"The project researcher classified {a['reviews']} reviews without consulting frozen AI predictions. {a['reviews']} reviews × {len(a['categories'])} fields = {a['comparisons']} comparisons. Original labels remain separate and restricted.")
        data=pd.DataFrame(a["categories"]).sort_values("agreement_pct")
        data["Matches"]=(data.agreement_pct*a["reviews"]/100).round().astype(int)
        st.dataframe(data.rename(columns={"category":"Field","agreement_pct":"Normalized agreement"}),column_config={"Normalized agreement":st.column_config.ProgressColumn(format="%.0f%%",min_value=0,max_value=100)},hide_index=True,height="content")
        st.caption("Each field uses 20 comparisons. The historical audit reports all 16 matches on 12 of 20 reviews. Review-level labels are unavailable.")
    else:
        disagreements()
        st.caption("The original classifications and disagreements are unchanged.")

def evidence_log():
    log=d.path.parents[2].joinpath("docs/PART1_EVIDENCE_LOG.md").read_text(encoding="utf8")
    views=["Audit Trail","AI Corrections"]
    v=st.radio("Evidence log",views,horizontal=True,label_visibility="collapsed") if ss.page==7 else None
    if ss.page==12:
        pipeline()
        sources()
        st.write(d.geo)
        st.write(d.objective)
        st.write("ChatGPT classified the three supplied files across 16 fields. Its exact model version and full prompt configuration were not recovered. Codex supported implementation and verification. The Ollama digests in the Evidence Log apply only to the earlier complaint study.")
        blind_validation_method()
        matrix()
    elif v==views[1]:
        st.markdown("## 5. "+log.split("## 5. ",1)[1].split("## 6. ",1)[0])
    if ss.page==12:
        st.write(d.limits)
        st.write("The sample is self-selected. Complaint concentration may amplify friction. Neither records nor tags are unique customers.")
        st.write("Keep discounts, coupons, memberships, pricing, professional earnings and professional management unchanged.")
        st.dataframe(pd.DataFrame(d.bundle["gaps"])[["gap"]].rename(columns={"gap":"Research gaps"}),hide_index=True)
    elif v=="Audit Trail":
        validation_summary()
        disagreements()
        st.caption("Only approved aggregates are exposed. Small and complementary cells stay withheld. No raw text, review IDs, URLs, or reconstructed intersections are released.")
    st.download_button("Download Part 1 evidence log",log,file_name="UC_Part1_Evidence_Log.md",mime="text/markdown")
    if v!="AI Corrections":
        with st.expander("Part 1 evidence log",expanded=v=="Audit Trail"): st.markdown(log)

titles=pages.copy()
titles[0]="Discovery & Opportunity Intelligence"
titles[1]="What Have We Learned About Our Customers?"
titles[4]="Explore the Evidence Behind Every Insight"
titles[5]="Ask Your Research"
st.title(titles[ss.page])
if ss.page==0:
    st.write("Understand customer needs, repeat-booking signals and potential product opportunities.")
elif ss.page==1:
    st.write("Eight research questions with published evidence, hypotheses and limitations.")
if ss.page in (1,2,3,4,8,9,10,11): controls()
elif ss.page==5: chips([d.scope])
elif ss.page==6: chips([f"{a['reviews']} Golden-set Reviews",f"{a['comparisons']} field comparisons"])
[overview,discovery,customers,opportunities,explorer,ask,validation,evidence_log,expectations,retention,segments,compare,evidence_log][ss.page]()
