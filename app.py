"""Public UC Discovery Studio using precomputed aggregate research."""
import json
import textwrap
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='UC Discovery Studio', page_icon='??', layout='wide')
NAVY = '#173451'
TEAL = '#087F73'
RUST = '#B56B40'
INDIGO = '#5D6BAA'
GREY = '#8795A5'
SAT = {'Satisfied': TEAL, 'Dissatisfied': '#C45D60', 'Mixed': '#D69A3C', 'Unknown': GREY}
st.markdown('''<style>
.block-container{max-width:1500px;padding-top:2rem;padding-bottom:3rem}
[data-testid="stMetric"]{background:white;border:1px solid #DFE6ED;padding:15px 18px;border-radius:12px;min-height:112px}
[data-testid="stMetricValue"]{color:#173451;font-size:2rem}
[data-testid="stSidebar"]{border-right:1px solid #DDE5EB}
h1,h2,h3{letter-spacing:-.025em} .hero{background:#173451;color:white;padding:22px 26px;border-radius:14px;margin-bottom:20px}.hero h2{color:white;margin:0;font-size:27px}.hero p{color:#D8E5EF;margin:8px 0 0}.eyebrow{font-size:11px;letter-spacing:2px;color:#B6D8D5;font-weight:700}
</style>''',unsafe_allow_html=True)

bundle = json.loads((Path(__file__).parent / 'outputs/reports/studio_aggregates.json').read_text(encoding='utf-8'))
totals = bundle['totals']
audit = bundle['audit']
opportunities = pd.DataFrame(bundle['opportunities'])
pages = ['Executive overview', 'Customer intelligence', 'Comparative analysis',
         'Retention intelligence', 'Opportunity lab', 'Evidence explorer',
         'Ask the research engine', 'Validation & methodology']

with st.sidebar:
    st.title('UC Discovery Studio')
    st.caption('Consumer growth • Research intelligence')
    page = st.radio('Workspace', pages, label_visibility='collapsed')
    st.divider()
    st.subheader('Research filters')
    cohort = st.radio('Research cohort', list(bundle['cohorts']),
                      format_func=lambda key: {'Broad': 'Indian-Market Research — 657',
                                               'Strict': 'Location & Service Identified — 96'}[key])
    selected = bundle['cohorts'][cohort]
    selectors = {}
    for field, label in [('service_category', 'Service category'), ('source', 'Source'),
                         ('customer_satisfaction', 'Customer satisfaction')]:
        labels = [row['label'] for row in selected['charts'][field]]
        selectors[field] = st.selectbox(label, ['All', *labels])
    st.caption('Service, source and satisfaction each highlight one published category in its own chart.')
    st.caption('Independent research prototype')

n = selected['n']
st.markdown(f'<div class="hero"><div class="eyebrow">URBAN COMPANY / CONSUMER GROWTH</div>'
            f'<h2>{page}</h2><p>Understand the next genuine household-service decision • '
            f'90-day repeat booking objective</p></div>', unsafe_allow_html=True)
st.caption(f'Active cohort · **{n:,} records**. Small groups and complementary cells are withheld.')
chart_number = 0


def chart(fig, height=340):
    global chart_number
    chart_number += 1
    fig.update_layout(template='plotly_white', height=height, margin=dict(l=12, r=22, t=22, b=12),
                      font=dict(color=NAVY, size=12), paper_bgcolor='white', plot_bgcolor='white',
                      legend=dict(orientation='h', y=-.2), legend_title_text='')
    fig.update_xaxes(automargin=True)
    fig.update_yaxes(automargin=True)
    st.plotly_chart(fig, width='stretch', key=f'{page}_{chart_number}')


def series(field, key=None):
    data = bundle['cohorts'][key or cohort]
    rows = pd.DataFrame(data['charts'][field], columns=['label', 'count'])
    rows['percentage'] = 100 * rows['count'] / data['n']
    rows['n'] = data['n']
    return rows


def bars(field, color=TEAL, heading=None, unknown=False):
    if heading:
        st.subheader(heading)
    rows = series(field)
    if not unknown:
        rows = rows[rows.label.ne('Unknown')]
    if rows.empty:
        st.info('No values for this measure are published in the selected cohort.')
        return
    rows = rows.sort_values('count')
    highlight = selectors.get(field, 'All')
    fig = px.bar(rows, x='count', y='label', orientation='h',
                 text=rows.percentage.map(lambda p: f'{p:.1f}%'),
                 custom_data=['percentage', 'n'], labels={'label': '', 'count': 'Review records'})
    colors = [color if highlight in ('All', label) else '#CAD5DF' for label in rows.label]
    fig.update_traces(marker_color=colors, textposition='auto',
                      hovertemplate='%{y}<br>%{x} of %{customdata[1]} (%{customdata[0]:.1f}%)<extra></extra>')
    chart(fig, max(230, min(550, 105 + 39 * len(rows))))


def satisfaction():
    st.subheader('Customer satisfaction')
    rows = series('customer_satisfaction')
    withheld = n - rows['count'].sum()
    if withheld:
        rows.loc[len(rows), ['label', 'count']] = ['Withheld categories', withheld]
    fig = px.pie(rows, names='label', values='count', hole=.62, color='label', color_discrete_map=SAT)
    pick = selectors['customer_satisfaction']
    if pick != 'All':
        fig.update_traces(pull=[.13 if label == pick else 0 for label in rows.label])
    chart(fig, 315)


def metrics(entries):
    for col, (label, value, description) in zip(st.columns(len(entries)), entries):
        col.metric(label, value, help=description)


def funnel():
    st.subheader('Data cleaning funnel')
    fig = px.funnel(x=[totals['mapped'], totals['eligible'], totals['strict']],
                    y=['AI mapped', 'Indian-market analytical', 'Location & service identified'],
                    labels={'x': 'Records', 'y': ''}, color_discrete_sequence=[TEAL])
    chart(fig, 260)
    st.caption(f"{totals['excluded']:,} records were excluded or held before the broad cohort. "
               'The strict subset is nested within the broad cohort.')


def top_signal(field):
    rows = series(field).query("label != 'Unknown'")
    if rows.empty:
        return 'No signal is displayed for this cohort.'
    top = rows.sort_values(['count', 'label'], ascending=[False, True]).iloc[0]
    return f'{top.label} appears in {int(top["count"])} of {n} records ({top.percentage:.1f}%).'


def aggregate_findings():
    return {
        'Positive experience signals': top_signal('return_drivers'),
        'Reported failure areas': top_signal('return_barriers_and_pain_points'),
        'Customer expectations': top_signal('customer_expectations'),
        'Repeat behavior': f"{totals['repeat']} reported repeat users in the broad {totals['eligible']}-record cohort. "
                           'Review evidence cannot establish an actual 90-day retention rate.',
        'Alternatives': top_signal('alternative_provider_type'),
    }


if page == 'Executive overview':
    metrics([
        ('Raw mapped', f"{totals['mapped']:,}", 'Fixed study total'),
        ('Active evidence', f'{n:,}', 'Selected analytical cohort'),
        ('Strict subset', totals['strict'], 'Fixed nested location and service subset'),
        ('Reported repeat users', totals['repeat'], 'Fixed broad-cohort count. Self-reported use.'),
    ])
    st.subheader('Where UC succeeds — and where customers struggle')
    left, right = st.columns(2)
    with left:
        bars('return_drivers', heading='Positive experience signals')
    with right:
        bars('return_barriers_and_pain_points', RUST, 'Reported failure areas')
    st.caption('Multiple labels can occur per review. Positive experience signals describe reported value.')
    left, right = st.columns(2)
    with left:
        satisfaction()
    with right:
        bars('customer_expectations', INDIGO, 'Customer expectations')
    left, right = st.columns(2)
    with left:
        bars('source', INDIGO, 'Source composition', True)
    with right:
        bars('service_category', TEAL, 'Service category coverage', True)
    funnel()
    st.subheader('Top opportunity hypotheses')
    for item in opportunities.head(3).itertuples():
        st.markdown(f'**{item.opportunity} — {item.score:.2f}/5**')
        st.write(item.problem)
    st.caption('Fixed full-study analyst ranking. Frequency and causal impact are unmeasured.')

elif page == 'Customer intelligence':
    left, right = st.columns(2)
    with left:
        bars('return_drivers', heading='Where UC wins')
        bars('customer_expectations', INDIGO, 'Customer expectations')
    with right:
        bars('return_barriers_and_pain_points', RUST, 'Where UC fails')
        bars('need_trigger', TEAL, 'Need triggers')
    bars('severity', RUST, 'Reported issue severity', True)
    st.caption('Severity is an inherited AI classification. Each rate uses the selected cohort denominator.')

elif page == 'Comparative analysis':
    st.subheader('Source-wise comparison')
    bars('source', INDIGO, unknown=True)
    st.subheader('Broad vs strict cohort sensitivity')
    dimension = st.selectbox('Compare signals', ['Pain points', 'Positive signals', 'Service categories', 'Source composition'])
    field = {'Pain points': 'return_barriers_and_pain_points', 'Positive signals': 'return_drivers',
             'Service categories': 'service_category', 'Source composition': 'source'}[dimension]
    broad = series(field, 'Broad').set_index('label')
    strict = series(field, 'Strict').set_index('label')
    shared = broad.index.intersection(strict.index)
    data = pd.concat([frame.loc[shared].reset_index().assign(Cohort=f'{key} (n={bundle["cohorts"][key]["n"]})')
                      for key, frame in [('Broad', broad), ('Strict', strict)]])
    if data.empty:
        st.info('No shared publishable categories for this comparison.')
    else:
        chart(px.bar(data, y='label', x='percentage', color='Cohort', orientation='h',
                     barmode='group', hover_data=['count', 'n'], color_discrete_sequence=[TEAL, INDIGO],
                     labels={'label': '', 'percentage': '% of cohort'}), 380)
    st.caption('The strict cohort is nested. Differences can reflect source composition.')
    st.subheader('Service category × pain-point heatmap')
    if cohort == 'Broad' and bundle['heatmap']:
        cells = pd.DataFrame(bundle['heatmap'])
        matrix = cells.pivot(index='category', columns='pain_point', values='band')
        matrix.columns = ['<br>'.join(textwrap.wrap(label, 11)) for label in matrix.columns]
        matrix.index = ['<br>'.join(textwrap.wrap(label, 21)) for label in matrix.index]
        fig = px.imshow(matrix, aspect='auto', zmin=0, zmax=4, color_continuous_scale='Teal',
                        labels={'color': '% band', 'x': 'Pain point', 'y': 'Service category'})
        fig.update_coloraxes(colorbar=dict(tickvals=list(range(5)),
            ticktext=['0–<20%', '20–<40%', '40–<60%', '60–<80%', '80–100%']))
        fig.update_traces(hovertemplate='%{y}<br>%{x}<extra></extra>')
        chart(fig, max(400, 130 + len(matrix) * 55))
        st.caption('Broad study only. Colors show percentage bands. Blank cells are withheld.')
    else:
        st.info('Select the broad cohort for the published banded heatmap.')

elif page == 'Retention intelligence':
    metrics([('Reported repeat users', totals['repeat'], 'Broad cohort, self-reported'),
             ('Actual 90-day rate', 'Unavailable', 'Review data cannot establish a retention rate')])
    left, right = st.columns(2)
    with left:
        bars('behavior_segment', INDIGO, 'Observed behavior segments', True)
        bars('alternative_provider_type', RUST, 'Alternative-provider mentions')
    with right:
        bars('return_intention', TEAL, 'Stated return intentions', True)
        bars('repeat_booking_pattern', TEAL, 'Repeat booking signals', True)
    st.caption('Return intentions, reported repeat use and alternatives describe different behaviors. '
               'Alternative mentions include intent or recommendations. Positive repeat detection was untested in the audit.')

elif page == 'Opportunity lab':
    st.subheader('Nine provisional opportunity hypotheses')
    ordered = opportunities.sort_values('rank', ascending=False)
    fig = px.bar(ordered, x='score', y='opportunity', orientation='h',
                 text=ordered.score.map(lambda value: f'{value:.2f}'),
                 labels={'score': 'Provisional score / 5', 'opportunity': ''}, color_discrete_sequence=[TEAL])
    fig.update_xaxes(range=[0, 5.3])
    chart(fig, 450)
    st.subheader('Retention relevance vs customer-side control')
    grouped = (opportunities.groupby(['control', 'relevance'])
               .agg(hypotheses=('opportunity', '<br>'.join), ranks=('rank', lambda ranks: ', '.join(map(str, ranks))))
               .reset_index())
    fig = px.scatter(grouped, x='control', y='relevance', text='ranks', custom_data=['hypotheses'],
                     labels={'control': 'Customer-side control (1–5)', 'relevance': 'Retention relevance (1–5)'},
                     color_discrete_sequence=[TEAL])
    fig.update_traces(marker_size=18, textposition='top center',
                      hovertemplate='%{customdata[0]}<extra></extra>')
    fig.update_xaxes(range=[.5, 5.5], dtick=1)
    fig.update_yaxes(range=[.5, 5.5], dtick=1)
    chart(fig, 345)
    st.caption('Fixed whole-study analyst assessments. Point labels show ranks at each coordinate.')
    st.subheader('Explore the problem, opportunity and research evidence')
    name = st.selectbox('Opportunity', opportunities.opportunity)
    item = opportunities[opportunities.opportunity.eq(name)].iloc[0]
    metrics([('Provisional score', f'{item.score:.2f}/5', 'Fixed study score'),
             ('Rank', int(item['rank']), 'Fixed analyst ordering'),
             ('Selected support', int(item.support_count) if pd.notna(item.support_count) else 'Withheld',
              'Curated support only. Counts below five withheld.')])
    for label, key in [('Customer problem', 'problem'), ('Counterevidence and boundary', 'boundary'),
                       ('Possible intervention', 'intervention'), ('Dependencies', 'dependency'),
                       ('Research question', 'question')]:
        st.markdown(f'**{label}** — {item[key]}')
    st.caption('Curated support is a lower bound. Provisional scores do not estimate retention impact or reach.')
    st.subheader('Research gaps')
    st.dataframe(pd.DataFrame(bundle['gaps']).rename(columns={'gap': 'Research gap', 'validation_action': 'Validation action'}),
                 hide_index=True, width='stretch')

elif page == 'Evidence explorer':
    st.subheader('Explore aggregate research findings')
    query = st.text_input('Search findings').strip().casefold()
    visible = {heading: finding for heading, finding in aggregate_findings().items()
               if query in f'{heading} {finding}'.casefold()}
    if not visible:
        st.info('No aggregate findings match this search.')
    for heading, finding in visible.items():
        with st.container(border=True):
            st.markdown(f'**{heading}**')
            st.write(finding)
    st.caption('The explorer indexes published summaries and cohort counts.')

elif page == 'Ask the research engine':
    st.subheader('Ask about the current research cohort')
    answers = aggregate_findings()
    answers['Top opportunities'] = ' · '.join(f'{r.opportunity} ({r.score:.2f}/5)' for r in opportunities.head(3).itertuples())
    selected_question = st.selectbox('Research question', list(answers))
    st.write(answers[selected_question])
    st.caption('Deterministic answers use the public aggregate bundle.')

else:
    st.subheader('Human–AI labeling agreement')
    metrics([('Normalized agreement', f"{audit['agreement']:.2f}%",
              f"{audit['normalized_matches']} / {audit['comparisons']}"),
             ('Informative non-metadata', f"{audit['informative_agreement']:.2f}%",
              f"{audit['informative_matches']} / {audit['informative_fields']}"),
             ('Golden-set reviews', audit['reviews'], f"{audit['comparisons']} field comparisons"),
             ('Disagreements', audit['disagreements'], 'Normalized disagreements')])
    st.write(f"{audit['normalized_matches']} of {audit['comparisons']} normalized comparisons matched. "
             f"The informative non-metadata subset matched in {audit['informative_matches']} of "
             f"{audit['informative_fields']} comparisons.")
    st.warning(f"Manual labeling independence could not be verified. {audit['joint_unknown']} fields were jointly Unknown. "
               'All return-status and repeat-pattern labels were Unknown. The audit measured observed agreement.')
    data = pd.DataFrame(audit['categories']).sort_values('agreement_pct')
    chart(px.bar(data, x='agreement_pct', y='category', orientation='h', color_discrete_sequence=[TEAL],
                 labels={'agreement_pct': 'Normalized agreement %', 'category': ''}), 640)
    funnel()
    st.subheader('Research methods')
    st.write('The broad cohort covers Indian-market candidates. The nested strict cohort requires location and service evidence. '
             'Inherited source and geography labels limit representativeness.')
