# IPL Data Story: does the toss decide the match?

![CI](https://github.com/Ratan-Upadhyay/ipl-data-story/actions/workflows/ci.yml/badge.svg)

**Short answer: these results give no convincing proof.** The toss winner won 51.6% of 1,218 decided matches. If the toss had no effect at all, a gap this large would still appear in 28 of 100 simulated IPL histories.

![Simulated IPL histories compared with the real result](images/toss.png)

Read the full story in [ipl_data_story.ipynb](ipl_data_story.ipynb).

## What the data shows

**Gujarat Titans have the best win share, but from only 77 matches.** Chennai and Mumbai have kept a high level over more than 260.

![Share of matches won per team](images/win_share.png)

**Captains now prefer to field first.** In 2010 about one in three chose it. In 2026 it was more than four in five.

![Share of toss winners who chose to field](images/field_first.png)

## The trap in the data

Four teams appear under two names, such as Delhi Daredevils and Delhi Capitals. Without joining them, every ranking would be wrong. A test checks that each team has one name.

## Data and limits

`data/ipl_matches.csv` has the results of 1,243 IPL matches from 2008 to 2026. It has no scores, players or pitch information, so it cannot say why a team won.

**Source:** the file was probably downloaded from Kaggle, but the exact dataset page was not recorded, so its author and license are not confirmed here. Several public IPL datasets cover the same 1,243 matches, and some of them credit [Cricsheet](https://cricsheet.org) as the original source. If you recognise this file as yours, please open an issue and it will be credited.

## Run it

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook ipl_data_story.ipynb
```

To run the tests: `pip install -r requirements-dev.txt && python -m pytest`
