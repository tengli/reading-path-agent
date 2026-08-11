# Reading Path Agent

## Problem

Users often do not only need a list of popular books. They need a
reading path based on their goal, existing knowledge, available time,
preferred language and desired difficulty.

## Target User

Readers who want to systematically learn a non-fiction topic.

Initial domains:

- history and social science
- AI applications and technology
- product and business
- urban history and cultural studies

## User Inputs

- learning goal
- prior knowledge
- books already read
- preferred languages
- desired difficulty
- weekly available hours
- total duration
- reading preferences

## Expected Output

A verified reading path containing 4–8 books, including:

- title
- author
- role in the path
- recommendation reason
- relationship to other books
- key reading questions
- estimated reading time
- sources
- confidence

## MVP Scope

User request
→ interpret learning goal
→ select verified books
→ arrange reading order
→ explain relationships
→ generate a realistic weekly plan

## Out of Scope

- social networking
- book purchasing
- fiction recommendations
- automatic Goodreads import
- multi-agent architecture
- unverified book generation