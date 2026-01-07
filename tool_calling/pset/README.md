# Recitation: Healthcare claims agent

This assignment walks through building a healthcare claims processing workflow agent using LlamaIndex with tools 
for eligiblity check, code validation, claim histry, and final claim decisions. This assignment introduced you to agentic AI patterns.

## Why Tool Calling Matters Here
LLMs may hallucinate and cannot execute business logic. As a result, we want to use tool calling to allow the LLMs to make more grounded decisions when determining if a patient's health insurance claim should be approved / denied. 

## Learning Objective:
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

5. You will build a procesing agent that automatically verfied patient eligiblity, validates media codes, queries claim history, makes approval decisions and sends notifications to patients. 

Tools are defined inside the tools folder to make it easier to read.

# Getting Started
Like recitation, make sure to create a `.env` file and add your OpenAI API Key

`OPENAI_API_KEY="sk..."`
