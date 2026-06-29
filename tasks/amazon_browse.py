"""Amazon browse demo task for BrowsePilot Agent."""

from browser_use import Agent

from tasks.config import SYSTEM_MESSAGE, get_browser_profile, get_llm

TASK = (
	"Go to amazon.com, search for 'wireless mouse', "
	'click the first product in the search results, '
	'and return the product title and price.'
)


async def run(*, headless: bool | None = None) -> str | None:
	agent = Agent(
		task=TASK,
		llm=get_llm(),
		browser_profile=get_browser_profile(headless=headless),
		extend_system_message=SYSTEM_MESSAGE,
	)
	history = await agent.run(max_steps=20)
	result = history.final_result()
	print(result or 'Task completed but no final result was returned.')
	return result
