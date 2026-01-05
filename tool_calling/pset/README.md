# Recitation: Healthcare claims agent

This recitation walks through building a healtcare claims processing workflow agent using LlamaIndex with tools 
for eligiblity check, code validation, claim histry, and final claim decisions. 

Learning Objective:
By the end of recitation, you will be able to:
* create a mock member database and claim history for an insurance senario
* create a work flow that takes in requests and approves / denies with basic fraud check
* understand how to create llm agent and interface with external tools 

# Overview
The healthcare claims agent notebook is organized into the following parts:
1. Environment Setup
2. Defining Tools
3. LlamaIndex Agent Implementatin
4. Processing Claims

Tools are defined inside the tools folder to make it easier to read.

# Getting Started
Like recitation, make sure to create a `.env` file and add your OpenAI API Key

`OPENAI_API_KEY="sk..."`




