"""BrowsePilot Agent — local Streamlit demo UI."""

import asyncio
import os
import sys

import streamlit as st

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tasks import amazon_browse, google_search
from tasks.config import validate_api_key

st.set_page_config(page_title='BrowsePilot Agent', page_icon='🧭', layout='centered')

st.title('BrowsePilot Agent')
st.caption('AI-powered browser task runner for defined web workflows')

task_options = {
	'Google Search': 'google',
	'Amazon Browse': 'amazon',
}
selected_label = st.selectbox('Select a task', list(task_options.keys()))
headed = st.checkbox('Show browser window (headed mode)', value=False)

if st.button('Run Task', type='primary'):
	try:
		validate_api_key()
	except SystemExit:
		st.error('OPENAI_API_KEY is not set. Copy .env.example to .env and add your key.')
		st.stop()

	task_key = task_options[selected_label]
	headless = not headed

	with st.spinner(f'Running {selected_label}... This may take a few minutes.'):
		if task_key == 'google':
			result = asyncio.run(google_search.run(headless=headless))
		else:
			result = asyncio.run(amazon_browse.run(headless=headless))

	if result:
		st.success('Task completed!')
		st.markdown('### Result')
		st.write(result)
	else:
		st.warning('Task finished but no final result was returned. Check the terminal for details.')

st.divider()
st.markdown(
	'**BrowsePilot Agent** uses the [browser-use](https://github.com/browser-use/browser-use) '
	'library (MIT License). Run tasks from the CLI: `python run.py google`'
)
