# Pokémon Labyrinth Dungeon Simulator

A lightweight Streamlit app to visualize the randomized labyrinth from Pokémon Diamond, Pearl, and Platinum so you can run it during a DnD session.

## Features
- Generates a randomized route with three pillar chambers and Giratina's lair.
- Tracks rooms visited, pillar inscriptions, and level boosts.
- Displays a grid map for quick table-side visualization.

## Getting started
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```
3. Open the provided local URL and click **Generate new labyrinth** to start.

## How it works
- The labyrinth is built from three random segments, each ending in a pillar chamber.
- The pillar inscriptions show the pillar order and the number of rooms seen so far.
- After the third pillar, the path leads to Giratina; paths longer than 30 rooms should be regenerated.
