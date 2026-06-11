prompt_a = """
I am a marketing manager at a retail company and we have just finished 
a three-month campaign. My team has collected customer feedback through 
an online survey and we now have about 500 responses stored in a 
spreadsheet. Each response includes the customer's age group, the 
product they purchased, their satisfaction rating from 1 to 5, and a 
short written comment. I need to present the findings to our CEO next 
Friday in a way that is easy to understand. Can you analyse this data 
for me, highlight which age groups and products have the lowest 
satisfaction scores, identify the most common complaints from the 
written comments, and summarise everything in a short paragraph I can 
use as an executive summary?
"""

prompt_b = """
Role: You are a data analyst helping a retail marketing team.
Task: Analyse customer survey data from a 3-month campaign.
Data: 500 responses containing age group, product purchased, 
satisfaction rating (1-5), and written comments.
Steps:
1. Identify age groups and products with the lowest satisfaction scores.
2. Extract the most common themes from the written comments.
3. Summarise findings in an executive summary paragraph.
Audience: CEO presentation on Friday.
Constraints: Keep the summary concise and free of technical jargon.
"""


# Task 1 """
Read both prompts above carefully, then answer the questions below as comments.

"""
Q8a: Which prompt do you think will get a better response from an AI?
Your answer: Promt B.
"""""

"""Q8b: Give TWO reasons to support your choice.
Reason 1: Clearly defined structure. Well defined role, objective, data provided and requirement of task
Reason 2: Step ny step process
"""
"""
Q8c: What is ONE strength of the prompt you did NOT choose?
Answer: It gives a better context so that the prompt can generate a response that is more suited for its use case
"""

# Task 2
# Rewrite either prompt by borrowing ONE element from the other
# to make it stronger. Explain what you borrowed and why.
"""
Answer prompt below. Explaination as comments

Role: You are a data analyst.

Context:
I am a marketing manager at a retail company. We completed a 3-month campaign and collected 500 survey responses including age group, product purchased, satisfaction rating (1–5), and written comments.
"""
#Unlike prompt 2, I incoperated more context into the situation, mainly my role and what I did. I also provided some background on data I collected.
"""
Task =
1. Identify age groups and products with the lowest satisfaction scores
2. Analyse comments to find common complaints
3. Provide a concise executive summary
"""
#Combined task and steps. It helps to map how each step fulfils each task
"""""
Audience
CEO presentation
Constraints:
- Keep it simple and non-technical
- Focus only on key insights
"""