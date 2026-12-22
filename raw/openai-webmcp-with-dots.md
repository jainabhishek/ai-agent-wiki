# Web-based agent collaboration with dots — OpenAI (Developers blog) (raw capture)

> Source: https://developers.openai.com/blog/webmcp-with-dots
> Publisher: OpenAI (Developers blog, topic: General) · Date: 2026-12-21
> Authors: Vik Bomma, Kevin Alwell
> Captured: 2026-12-22 via curl, HTML converted to text (condensed)
> Note: agent-written capture. It keeps headings, identifiers, and the example values, and paraphrases the prose. Site navigation is left out. Figure 1 is a video of a scripted browser test and was not viewed. The post gives no measured results.

## (Intro)

- Subtitle: with WebMCP, a customer's dot can come back to a site and finish a booking on the customer's terms.
- A dot is a customer's proactive assistant. A site's agent may hear from the customer one day and from the customer's dot the next.
- Shop example: an item is out of stock, and the customer tells the dot to check tomorrow and buy only at an unchanged price. The site's agent can look up today's price, but the dot also needs yesterday's price to know if it may order or must ask.
- Main example: an appointment booked by a dot and a site's agent in two visits.

## What each agent knows

- The dot knows the customer's availability and whether a fee is acceptable. The site's agent knows open times and prices.

| Customer request | Business goal | What the site's agent does |
|---|---|---|
| A Thursday slot after 5 with no fee | Fewer abandoned requests | Saves the request, so the assistant can check again if Thursday is full |
| Help with an unknown charge | Faster support | Sends the case to the right team and summarizes earlier attempts |
| Several auto insurance quotes | Faster quoting | Collects what insurers need |

## A Thursday evening appointment

- The request: this Thursday after 5 p.m., only without a fee; if nothing is open, try again tomorrow.
- Posted hours tell the dot that Thursday evenings exist. If the site uses robots.txt, crawlers must be able to read that page. Live openings come from the site's agent on the booking page.

### How your agent's answer shapes the next visit

- "No evening appointments" is ambiguous: this week, or always? "This Thursday evening is full" tells the dot that a cancellation could change the answer.
- If the site saves the conversation, the dot can return and ask only if there are openings now.

### When a time opens up

- The next day the dot sends back the conversation ID. The site verifies that the dot may access the saved request, and the agent checks the schedule again. A 6 p.m. slot with no fee is open, so the agent returns a booking link.
- At checkout the site checks the customer's authorization for a booking on those terms. If there is now a fee, the dot must get approval. Even when terms match, the site or the dot's settings may ask for confirmation.
- The dot sends the customer the confirmation. If the dot retries, the site returns the same booking.

## Where WebMCP fits

- WebMCP is a "proposed" browser API that lets a site offer tools to compatible assistants. The example registers a single tool, `message_agent`, which reaches the same agent that customers reach through chat.
- The site's agent chooses when to read the schedule and when to call the booking service. The dot needs no knowledge of how appointments are stored.
- Diagram: in the browser, the dot calls `message_agent` through WebMCP. On the server, the site's agent selects approved tools: the live schedule (read-only access) and the booking service, which verifies permission.

### How the dot picks up the conversation

- `conversation_id` is an optional parameter, because the first call has none. In the demo `/api/chat` returns `c42` with the first reply, and the dot sends `c42` the next day.
- The ID only says which conversation to look up. The server must still check the dot's access.

## What the first visit can't tell you

- A dot that hears an ambiguous answer and never returns leaves the same booking data as a normal first visit. So watch a dot try the task on the site as it is today: completion rate shows how often it succeeds, and the conversation shows where it got stuck.
- Then run an A/B test that adds WebMCP only for that exchange. A registered tool may go unused, so check in the dot's browser that it can find the tool, call it, understand the reply, and follow up.
- Suggested metric: of the customers with no opening on the first visit, the share that booked within a week, split by whether the assistant followed up.
- A booking with a fee that the customer never accepted would still count as a booking. So also check that the dot kept to the customer's terms, and that a retry made no duplicate booking or charge.
