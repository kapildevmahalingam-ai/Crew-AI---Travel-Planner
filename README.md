# CrewAI Travel Planner Agent

**Assignment:** Social Eagle — Week 4 Day 3: Build a CrewAI Travel Planner Agent  
**Author:** Kapildev Mahalingam (`kapildevmahalingam-ai`)

A lightweight single-agent **CrewAI** application that takes a city name from the user and returns a concise, actionable shortlist of 3 must-visit places with practical tips.

---

## Project Structure

```text
travel-planner/
├── travel_planner.py   # Main CrewAI application script
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template (safe to commit)
├── .gitignore          # Prevents committing .env and venv/ to GitHub
└── README.md           # Full documentation, flow diagram, and setup guide
```

---

## Application Flow

```text
┌───────────────────────────┐
│   User runs script        │
│   python travel_planner.py│
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│  load_dotenv() loads      │
│  OPENAI_API_KEY & MODEL   │
│  from .env / environment  │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│  Prompt user via input()  │
│  "Which city? "           │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│  Initialize CrewAI Agent  │
│  Role: Local Travel       │
│  Planner (verbose=True)   │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│  Create Task with {city}  │
│  placeholder & strict     │
│  3-item expected_output   │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│  Assemble Crew & run      │
│  crew.kickoff(inputs=     │
│    {"city": city})        │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│  Print verbose reasoning  │
│  + final 3-place list     │
└───────────────────────────┘
```

---

## Setup Instructions (Windows / PowerShell)

1. **Extract or navigate to the project folder**
   ```powershell
   cd D:\SocialEagle\Program\travel-planner
   ```

2. **Create and activate a virtual environment**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install required packages**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Configure your `.env` file**
   * Copy `.env.example` to `.env`:
     ```powershell
     Copy-Item .env.example .env
     ```
   * Open `.env` and replace `your-openai-api-key-here` with your real OpenAI API key.
   * *(Note: `MODEL` defaults to `openai/gpt-4o-mini` — letter `o`, not zero `0`.)*

   Alternatively, set them directly for the current PowerShell session:
   ```powershell
   $env:OPENAI_API_KEY="your-openai-api-key"
   $env:MODEL="openai/gpt-4o-mini"
   ```

---

## Running the Application

```powershell
python travel_planner.py
```

### Example Output
```text
Which city? Jaipur

1. Amber Fort — Hilltop fort with mirrored halls (Sheesh Mahal); go early to beat the crowds.
2. Hawa Mahal — Iconic pink sandstone facade built for royal breeze-watching; best in morning light.
3. City Palace — Royal courtyards blending Rajput and Mughal styles with a textile museum inside.
```

---

## GitHub & Assignment Submission Checklist

- [ ] Test with **3 different cities** (e.g., `Jaipur`, `Chennai`, `Tokyo`) to confirm dynamic suggestions.
- [ ] Verify `.env` is **ignored by Git** (never commit or push your API key).
- [ ] Push `travel_planner.py`, `requirements.txt`, `.env.example`, `.gitignore`, and `README.md` to GitHub.
- [ ] Share the GitHub repository link in WhatsApp.
- [ ] Capture a screenshot of one full run showing `verbose=True` output above the 3 suggestions.
- [ ] Record a short video of the script running and post it in the community.
