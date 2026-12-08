import os

import pandas as pd
import requests
import streamlit as st

st.set_page_config(page_title='Small Business Loans', layout='wide')
st.title('Small Business Lending | Metro Atlanta')
st.caption('2025 Mastercard IGS · USA benchmark · selected census tracts')
try:
    response = requests.get(os.getenv('API_URL', 'http://127.0.0.1:8000')
                            + '/tracts', timeout=10)
    response.raise_for_status()
    df = pd.DataFrame(response.json())
except (requests.RequestException, ValueError):
    st.error('API unavailable. Start the backend and refresh.')
    st.stop()
if df.empty:
    st.info('No records available.')
    st.stop()
counties = st.multiselect('Counties', sorted(df.county.unique()),
                          default=sorted(df.county.unique()))
search = st.text_input('Search census tract ID')
view = df[df.county.isin(counties) & df.tract_id.str.contains(
    search, regex=False)]
if view.empty:
    st.info('No matching records.')
    st.stop()
means = view.groupby('county').loan_score.mean()
a, b, c = st.columns(3)
a.metric('Tracts', len(view))
b.metric('Mean lending percentile', f'{view.loan_score.mean():.1f}')
c.metric('Equal-county mean', f'{means.mean():.1f}')
st.subheader('Lending percentile by county (sample only)')
st.bar_chart(means)
st.subheader('Lending and overall IGS by tract')
st.bar_chart(view.set_index('tract_id')[['loan_score',
                                       'inclusive_growth_score']])
st.subheader('Business growth vs lending percentile')
st.scatter_chart(view, x='business_growth', y='loan_score', color='county')
st.subheader('Data quality and representation')
st.write(view.groupby('county').size().rename('Sample count'))
st.write(view.isna().sum().rename('Missing values'))
st.warning('Percentiles are not approval rates. Equal county weighting '
           'reduces sample imbalance but cannot establish lending fairness.')
st.dataframe(view, hide_index=True)
st.download_button('Export filtered CSV', view.to_csv(index=False),
                   'tracts.csv', 'text/csv')
