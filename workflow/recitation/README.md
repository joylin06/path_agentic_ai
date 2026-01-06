# Trip Planner Agent

This recitation covers a workflow agent that is responsible for planning a team trip for a conference. There is a budget cap of $2000 per person on the trip. The agent is responsible fo looking up flights and hotels and them emailing the resulting itinerary to the travelers. "Emailing" will happen by sending itinerary to inbox folders as txt files. 

# Getting Started
To get started, create a `.env` file and add the following:
* SerpAPI api key
  * SerpAPI is the API used to look up real google flights and hotel information
* OpenAI api key
* Github Personal Access Token

# Tools
Tools are located inside the tools folder. Tools include employee lookup, flight search hotel search, and email sending. 

# Workflow
Workflow logic is written inside `planner.ipynb`
'
   