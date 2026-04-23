# Twitch Ad Nuke Test Plan (with camofox-browser + NodeMaven)

## Objective
Test the feasibility of generating Twitch ad impressions (pre-rolls) using camofox-browser locally, with NodeMaven proxies, and confirm if bots are being counted as viewers.

---

## Steps & Planning

### 1. Environment Setup
- Clone and install camofox-browser: https://github.com/jo-inc/camofox-browser
- Ensure Node.js and npm are installed
- Run: `npm install && npm start` (default REST API at http://localhost:9377)

### 2. Proxy Preparation
- Obtain a list of NodeMaven residential/mobile proxies (preferably Tier 1 countries)
- Format: one proxy per line, with credentials if needed


### 3. Automation Script & Control (Python Console GUI)
- Start with a simple Python console GUI:
  - Waits for user to type "START" to begin
  - Launches one or more camofox-browser sessions (bots) via REST API
  - Each session opens the Twitch channel (e.g., joojfps) as a guest
  - Logs all actions and errors to the console in real time
- For advanced tests (after initial validation):
  - Assign a unique proxy to each session (from NodeMaven list)
  - Use camofox-browser REST API to create a new session with the proxy
  - Open the Twitch channel URL
  - Wait for pre-roll ad to play (optionally, wait longer to check for viewer count)
  - Close the session after a randomized delay
- Repeat batches as needed

### 4. Monitoring & Validation
- Use Twitch dashboard to monitor "visualizações ao vivo" and viewer count
- Optionally, inspect the DOM or network in each session to confirm ad playback
- Log all bot actions, proxy/fingerprint usage, and any errors in the console and/or to a file

### 5. Scaling & Adjustments
- Start with a single bot for initial validation
- Gradually increase batch size (5–10 viewers, then more) as results are confirmed
- Adjust delays, proxy rotation, and session persistence as needed for stealth

### 6. Next Steps
- If successful, port the script and plan to other PCs/VMs for distributed testing
- Refine the Python GUI and automation for higher efficiency, stealth, and proxy management

---

## Notes
- No Twitch account login required (guest sessions)
- Focus on pre-roll ad impressions for initial tests
- Use only high-quality proxies for best results
- Document all findings and issues for future reference

---

**Prepared for cross-PC transfer and Copilot continuity.**

---

**Recent Update (2026-04-23):**
- Initial automation will use a simple Python console GUI that launches bots and logs actions.
- Advanced proxy and fingerprint management will be added after basic functionality is validated.
