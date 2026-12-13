# From AI Conversations to AI Capabilities: Understanding MCP

English speaker notes · 10 slides · 30 minutes · Day 1, 18 December 2026

Open the [browser presentation](../../../web/day1-presentation.html) at minute 08, after the opening challenge. Finish at minute 38. Keep notes on a separate screen while sharing only the deck. Timings include short audience responses; these are planned, not physically measured. If time is short, ask one response per question and retain the architecture and request slides.

## Slide 01 — AI is becoming a system, not just a model

**Timing:** 2 min · session 08–10.

**Core message:** External operations extend learned capabilities.

### Speaking notes
Connect the opening challenge to the evolution of AI. Traditional machine learning can classify or predict; generative AI produces content; tool-enabled applications can also request external operations. These capabilities coexist rather than replace one another. A language model alone is not necessarily an agent. An agentic application may use a model to choose actions and inspect results within a controlled process. Today we focus on the connection to tools rather than training models or building autonomous agents. The workshop goal is to create small, reliable capabilities for science and education.

**Ask:** Which external action would be useful in your own work?

**Listen for:** A data lookup, calculation or other concrete operation.

**Transition:** What happens when the evidence is missing?

## Slide 02 — A fluent answer is not evidence

**Timing:** 3 min · session 10–13.

**Core message:** Correct numbers still do not establish causation.

### Speaking notes
Return to the opening example. A finished at 85, B at 70; the initial scores were 75 and 50. Gains are 10 and 20. A final score is not a gain. A model can reason from explicitly supplied data and may acknowledge that information is missing. It is not guaranteed access to a particular local dataset, database or computation. Do not claim that every model without tools hallucinates. Even the correct comparison does not prove that a teaching method caused the result. These two averages are a different example from the ten-record reference used later.

**Ask:** What else would you need to establish the effect of a teaching method?

**Listen for:** An appropriate study design, comparison and relevant controls; not final scores alone.

**Transition:** How can we provide a reliable external operation?

## Slide 03 — From chatbot to tool-enabled assistant

**Timing:** 3 min · session 13–16.

**Core message:** Tools are distinct from instructions, memory and generated text.

### Speaking notes
A chat interface produces responses from a model and supplied context. In a tool-enabled application, the model may suggest a named operation. The host manages the interaction and permissions, invokes the client and supplies the result to the model. The host may also allow direct tool calls with no model at all, as our local toolbox does. Instructions and memory can guide behavior but are not themselves external operations. A model is not automatically granted access to files or databases. Not every useful system requires an autonomous agent: one well-defined read-only function may be enough.

**Ask:** Can a calculation tool run with the model switched off?

**Listen for:** Yes, a direct client can call the server without a model.

**Transition:** Define a tool as a contract.

## Slide 04 — An AI tool is a contract

**Timing:** 3 min · session 16–19.

**Core message:** Validate the arguments and independently predict the result.

### Speaking notes
Introduce calculate_learning_gain, a real reference tool. The input is a group identifier, A or B. The function reads a validated ten-record synthetic CSV and computes the mean of paired score differences. The structured result includes group, count, means, mean_gain and unit. Group A's expected mean is 22.0 points. These are expected values until execution is observed. The input schema describes the argument shape; the server must still validate the allowed domain. A tool can execute successfully yet answer the wrong question. This simple contract connects Day 2 experiments to Day 4 designs.

**Ask:** What should happen if we request group C?

**Listen for:** Explicit rejection, followed by a valid retry.

**Transition:** How can several applications discover and call the same operation?

## Slide 05 — The integration problem

**Timing:** 3 min · session 19–22.

**Core message:** A shared protocol reduces interface work; compatibility and permissions still matter.

### Speaking notes
Imagine three AI applications and three academic services. Bespoke integration for each pair creates many possible interfaces. A shared protocol defines how compatible applications and servers describe capabilities and exchange messages. This reduces custom interface work and enables reuse. The illustration is conceptual, not a central broker or network architecture. Each host establishes its own client-server connections. A common protocol does not automatically grant permissions, remove implementation work or make every server compatible with every host. Authentication and data governance remain important.

**Ask:** Why might the same academic tool be useful to several AI applications?

**Listen for:** Reuse a tested operation instead of reimplementing separate integrations.

**Transition:** Introduce MCP explicitly.

## Slide 06 — Model Context Protocol

**Timing:** 4 min · session 22–26.

**Core message:** MCP is a communication protocol, not a model, database or agent.

### Speaking notes
Expand Model Context Protocol. A compatible host uses an MCP client to communicate with a server; the protocol defines common messages and capabilities. In this workshop we focus on discovery and tool execution. MCP also supports resources and prompts, introduced conceptually. The language model itself need not speak MCP: the host and client handle the protocol. Standard input/output (stdio) is the local subprocess transport. Streamable HTTP is a network-capable transport. A transport specifies how messages move, not the business logic. The host must configure and authorize access. A direct client can use tools without any model.

**Ask:** Is MCP an LLM? Must a language model be running for direct calls?

**Listen for:** No to both. The client/server protocol is distinct from the model.

**Transition:** Identify the components and their boundaries.

## Slide 07 — Inside the MCP architecture

**Timing:** 4 min · session 26–30.

**Core message:** Our reference implements three read-only tools, not every MCP capability.

### Speaking notes
Point to the host as the application coordinating users, models, permissions and clients. In the local toolbox the backend orchestrates requests and the Python client launches the server as a subprocess. The client communicates with the server over a transport. The server publishes tools, resources or prompts as supported. Tools are callable operations; resources make context data available; prompts provide reusable templates. The reference implements tools only. The server reads a synthetic CSV through ordinary functions; the arguments do not permit arbitrary file paths, commands or writes. Remote HTTP access is optional and must be independently verified before use.

**Ask:** Which component calculates the mean? Which sends the protocol message?

**Listen for:** The server function calculates; the client exchanges MCP messages.

**Transition:** Follow a single request.

## Slide 08 — Follow one tool request

**Timing:** 3 min · session 30–33.

**Core message:** Evidence of execution does not prove every model conclusion.

### Speaking notes
After session initialization, the client can discover tools using tools/list. The host or model can choose compare_groups; the client sends tools/call with group_a A and group_b B. The server validates the arguments, executes the calculation and returns structured data or an error. The expected ten-record results are A 22.0, B 7.8 and difference 14.2 points. A trace can show which operation ran, its arguments and the observed result. If a model uses the output, it may still misinterpret the numbers. The diagram simplifies initialization and negotiation. In the demonstration distinguish actual direct calls, optional verified model calls and simulation.

**Ask:** What evidence proves the tool actually ran?

**Listen for:** The observed tool name, arguments, returned result and execution status, not fluent text alone.

**Transition:** Consider three academic applications.

## Slide 09 — MCP for science and education

**Timing:** 3 min · session 33–36.

**Core message:** Choose one case or your own narrow professional problem; use public or synthetic data.

### Speaking notes
Research Data Analyst compares synthetic learning gains and is the actual reference case in the toolbox. Academic Literature Assistant works on six fictional metadata records, not real publications; it cannot establish findings or quality. Research Project Planner computes completed planned hours, 13 of 33, or 39.4 percent, not actual productivity. All three have separate implemented Python starter projects, while the central toolbox exposes research tools only. Ask learners to formulate a small question with an intended user, permitted data, explicit output and invalid-input rule. Avoid promising a general autonomous research assistant.

**Ask:** What recurring academic question could one read-only operation answer?

**Listen for:** One concrete question, data source and output.

**Transition:** Show how the five days build toward a design or server.

## Slide 10 — From AI user to AI tool creator

**Timing:** 2 min · session 36–38.

**Core message:** Verify what a tool actually does, not how impressive it looks.

### Speaking notes
Today we understand the need for external capabilities and see a real example. Day 2 explores changed inputs and missing data. Day 3 compares discovery, valid call, invalid call and recovery, then a plain function with its MCP wrapper. Day 4 produces a personal design; prepared Advanced learners can adapt a starter using optional AI-assisted coding, reviewing changes and predicting test results independently. Day 5 evaluates evidence and professional usefulness; no compulsory presentation. Essential requires no coding or AI account. Advanced requires three real read-only tools, a personal adaptation and reproducible tests; no paid model or remote endpoint is required. Submission is 30 December, with exact cutoff and channel pending.

**Ask:** In one sentence, what does MCP enable?

**Listen for:** A standard way for compatible AI applications to discover and use external capabilities.

**Transition:** Open the instructor demonstration.

## Guardrails
Opening averages (10 and 20) differ from the ten-record reference (22.0 and 7.8). MCP is not a model, broker or guarantee of correctness. The reference implements tools only. Expected figures are not observed calls. Keep unverified model and remote services disabled. AI-assisted coding is optional; review generated changes and independently predict tests. Physical rehearsal remains deferred.

## S16 delivery cue
After the 30-minute deck, demonstrate direct Toolbox calls first, then prepared CP0 and CP1. Change the tool docstring in a disposable CP1, rediscover using describe_tools.py and rerun the probe. Day 2 Advanced uses CP2 to adapt two tools; Day 4 continues that project to three. Essential observes; no required coding. See the current Day 1 runbook.

### Current S16 route reminder
Days 2 and 4: Essential 40 minutes each (35–45 acceptable); Advanced 180 minutes total each, including Essential. Day 2: adapt two personal read-only tools from CP2 and save a private checkpoint (commit or reviewed ZIP). Day 4: continue the same Day 2 folder, add the third tool, test all three and save a private checkpoint. CP3/CP4 are separate recovery references; never overwrite the personal project.
Use the [current independent instructions](independent.md) and [private checkpoint](../../../web/advanced-checkpoint.txt). This is a facilitation reminder, not an additional slide or extra time.
