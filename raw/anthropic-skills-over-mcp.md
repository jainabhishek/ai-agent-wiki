# MCP servers can now ship skills, run tasks, and more — Anthropic (claude.com articles) (raw capture)

> Source: https://claude.com/resources/articles/skills-over-mcp-tasks-and-more
> Publisher: Anthropic (claude.com articles) · Date: 2026-11-24 (page carries an update dated 2026-12-18)
> Author: none named
> Captured: 2026-12-22 via curl of the page HTML, converted to text (condensed)
> Capture policy: agent-written paraphrase of a copyrighted page. It keeps the headings, numbers, and names; quotes are short.

Page labels: Category Product updates · Product Claude apps, Claude Platform · Reading time 6 min. The page title ends "with Claude".

Update of 2026-12-18: Skills over MCP is now generally available. The original intro still says public beta.

Launch summary:
- Skills over MCP: servers ship skills next to their tools. Tasks and Elicitation: generally available. File Uploads: rolling out soon.
- Anthropic launched the Model Context Protocol (MCP) two years earlier. The post says Claude can now treat a server more like another agent: learn from it, delegate to it, and trade input and files.

## Ship expertise alongside tools with Skills over MCP
- A tool name or description says what a server can do, not how to handle a use case. Servers can now publish skills for longer, multi-step work. Claude loads a skill only when needed, so context use stays low. Skills update with the server; users install nothing extra.
- Contents: best practices, step-by-step workflows, or playbooks tailored to one account or organization.
- Users: Shopify (design and update an online store), HubSpot (customer onboarding), Atlassian (organizational context), Carta (draft and issue equity from a document; coming soon).
- Availability: Claude and Claude Code. Default on: Pro, Max, and Ultra. Off by default for Team and Enterprise; the organization can enable it.

## MCP servers can now take on long-running, interactive work with Claude
- **Tasks** (long-running work): tool calls once had to finish before Claude continued. A server can now run slow operations, or full agent loops, while Claude works and collects the result later. ZoomInfo uses it for deeper account and contact research that once took several prompts.
- **Elicitation** (input mid-call): a server pauses to ask the user through a form or link, then resumes. Supabase confirms costs before a paid project and before destructive SQL. Railway asks before destructive changes such as removing a service. GitHub makes users type the repository name before an agent deletes it.
- Tasks and Elicitation: generally available to Pro, Max, and Ultra users of Claude and Claude Code; rolling out to Team and Enterprise.
- **File Uploads** (extension): sends PDFs, spreadsheets, and images to a server outside the context window. Coming soon to Pro, Max, and Ultra, and to eligible Team and Enterprise plans.

## Add support to your plugins today
The features belong to the open MCP spec and its extensions, so they work in any compatible client.

## Built on stronger foundations for connecting agents in production
- Over 700 million monthly SDK downloads; over 10,000 MCP connectors for Claude.
- Token use: tool search loads definitions on demand and can cut their context by over 85% in multi-server setups.
- Scale: the newest MCP spec is stateless, and Claude products support it.
- Authorization: the Enterprise Managed Auth extension lets admins authorize supported servers once; users then connect automatically.
- Interaction: the MCP Apps extension shows full interfaces beside the conversation or full screen.

## Thank you to the MCP community
The Agentic AI Foundation hosts MCP as an open standard.
