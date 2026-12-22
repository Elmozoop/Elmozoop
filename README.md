<img src="assets/hero.svg" width="100%" alt="Yash Raj, AI/ML student in Jaipur, India. I build AI agents, data projects and apps people can use.">

Hi, I'm Yash, an AI/ML student from Jaipur, India. Here's what I've built, what each project does and how it works.

## Projects

### HR Support Agent

**An AI assistant that answers a company's hiring-policy questions.**

<a href="https://github.com/Elmozoop/naukri-support-agent-"><img src="assets/support-agent.svg" width="100%" alt="Chat with the HR Support Agent. It answers a question about notice periods, and says I don&#39;t know when asked how to cook a risotto."></a>

- **What it does:** answers questions from a set of HR documents, looks up job applications and flags the urgent ones. If the documents don't cover a question, it says "I don't know" instead of guessing.
- **How it works:** LangGraph sends each message to the right step. For policy questions, it finds the matching passages and answers only from those (RAG). It also hides personal data and blocks prompt injection.
- **Built with:** Python, LangGraph, Chroma, FastAPI, MCP
- **Status:** capstone project, based on a Naukri.com brief. It runs on a mock LLM, so you can try it without API keys.

[View the code](https://github.com/Elmozoop/naukri-support-agent-)

### Expressway Watch

**A tracker that uses satellite images to show how much of India's new expressways has been built.**

<a href="https://expresswaywatch.netlify.app"><img src="assets/expressway-watch.webp" width="100%" alt="The Expressway Watch dashboard, showing that 35% of the tracked Delhi-Amritsar-Katra Expressway is paved."></a>

- **What it does:** shows which parts of a road are not started, cleared, in earthwork or paved, for every quarter since 2020. It covers 620 km across five expressways.
- **How it works:** it splits each road into 2 km pieces, then reads plant cover and surface brightness from free Sentinel-2 images to work out the stage of each piece.
- **Does it work?** On the finished Ganga Expressway, it saw 66 of 70 pieces paved before the road opened.
- **Built with:** Python, Jupyter, rasterio, three.js

[Open the live dashboard](https://expresswaywatch.netlify.app) · [View the code](https://github.com/Elmozoop/expressway-watch)

### Satsuma

**A Windows app that converts and edits files while you drag them.**

<a href="https://github.com/Elmozoop/Satsuma/releases/latest"><img src="assets/satsuma.webp" width="100%" alt="Satsuma in use: a photo is dragged, a ring of formats opens, and the photo is dropped on WEBP."></a>

- **What it does:** hold Shift while dragging a file and a ring of actions opens at your cursor. Drop the file on one to convert, compress, trim or merge it.
- **What it handles:** images, videos, audio, PDFs and Office files, with nearly 90 conversions and tools.
- **Is it safe?** Everything runs on your PC. Your original file is kept, and every result has an undo.
- **Built with:** Python, PySide6, FFmpeg

[Download for Windows](https://github.com/Elmozoop/Satsuma/releases/latest) · [View the code](https://github.com/Elmozoop/Satsuma)

### More projects

<p align="center">
<a href="https://github.com/Elmozoop/doc-lens-"><img src="assets/doc-lens.svg" width="250" alt="DocLens, a document summariser"></a>
<a href="https://github.com/Elmozoop/MessOs"><img src="assets/smart-mess.svg" width="250" alt="Smart Mess, a hostel food-waste app"></a>
<a href="https://github.com/Elmozoop/Insight_XR"><img src="assets/insight-xr.svg" width="250" alt="Insight XR, 3D science lessons"></a>
</p>

**[DocLens](https://github.com/Elmozoop/doc-lens-): a document summariser.** Give it a PDF, Word or text file and it returns a summary, keywords and a mind map. It ranks sentences by how often key words appear and where they sit. Everything happens in your browser. Built with JavaScript.

**[Smart Mess](https://github.com/Elmozoop/MessOs): a hostel food-waste app.** Students confirm or skip meals, so the kitchen knows how much to cook, and staff get a dashboard for tracking waste. It's a work in progress with no backend yet. Built with React, TypeScript and Tailwind CSS.

**[Insight XR](https://github.com/Elmozoop/Insight_XR): science lessons in 3D.** It has seven interactive lessons on topics such as circuits, DNA and the solar system, with quizzes and an AI tutor you can ask for help. Built with Three.js, Firebase and Gemini.

## My year on GitHub

Each block is one day. The taller it is, the more I contributed.

<img src="https://raw.githubusercontent.com/Elmozoop/Elmozoop/output/contributions.svg" width="100%" alt="My GitHub contributions over the last year, drawn as a 3D landscape">

## Tools I use

<img src="assets/stack.svg" width="100%" alt="Data and machine learning: Python, Jupyter, NumPy, pandas, scikit-learn, Hugging Face. AI agents, backend and desktop: LangGraph, MCP, FastAPI, Docker, pytest, PySide6. Web apps: TypeScript, React, Next.js, Three.js, Tailwind, Firebase.">

I also practise algorithms in Java. My [DSA repository](https://github.com/Elmozoop/DSA) has 190+ LeetCode solutions.
