import random
from dataclasses import dataclass
from datetime import datetime
from typing import List

import streamlit as st


@dataclass(frozen=True)
class Room:
    index: int
    kind: str
    label: str
    rooms_seen: int


ROOM_ICONS = {
    "Entry": "🟢",
    "Labyrinth": "⬜",
    "Pillar 1": "🟦",
    "Pillar 2": "🟪",
    "Pillar 3": "🟥",
    "Giratina": "⭐",
}


def build_route(seed: int, min_segment: int, max_segment: int) -> List[Room]:
    rng = random.Random(seed)
    segments = [rng.randint(min_segment, max_segment) for _ in range(3)]
    rooms: List[Room] = []

    def add_room(kind: str, label: str) -> None:
        rooms.append(
            Room(
                index=len(rooms) + 1,
                kind=kind,
                label=label,
                rooms_seen=len(rooms) + 1,
            )
        )

    add_room("Entry", "Labyrinth Entrance")
    for pillar_idx, segment_len in enumerate(segments, start=1):
        for step in range(segment_len):
            add_room("Labyrinth", f"Winding Corridor {pillar_idx}.{step + 1}")
        add_room(f"Pillar {pillar_idx}", f"Pillar Chamber {pillar_idx}")
    add_room("Labyrinth", "Final Approach")
    add_room("Giratina", "Giratina's Lair")
    return rooms


def snake_coordinates(total: int, columns: int) -> List[tuple[int, int]]:
    coords = []
    rows = (total + columns - 1) // columns
    for row in range(rows):
        for col in range(columns):
            actual_col = col if row % 2 == 0 else columns - 1 - col
            coords.append((row, actual_col))
    return coords[:total]


def render_grid(rooms: List[Room], current_index: int, columns: int) -> str:
    total = len(rooms)
    coords = snake_coordinates(total, columns)
    rows = (total + columns - 1) // columns
    grid = [["·" for _ in range(columns)] for _ in range(rows)]

    for idx, room in enumerate(rooms[: current_index + 1]):
        row, col = coords[idx]
        icon = ROOM_ICONS.get(room.kind, "⬜")
        grid[row][col] = icon

    lines = [" ".join(row) for row in grid]
    return "\n".join(lines)


def pillar_summary(rooms: List[Room], current_index: int) -> List[Room]:
    return [
        room
        for room in rooms[: current_index + 1]
        if room.kind.startswith("Pillar")
    ]


def render_app() -> None:
    st.set_page_config(page_title="Pokémon Labyrinth Dungeon Simulator", layout="wide")
    st.title("Pokémon Platinum Labyrinth Dungeon Simulator")
    st.write(
        "Use this simulator during your session to visualize the randomized path through the "
        "Pokémon Diamond/Pearl/Platinum labyrinth. After three pillar rooms, Giratina awaits."
    )

    with st.sidebar:
        st.header("Generator settings")
        seed = st.number_input("Seed", value=117, min_value=1, step=1)
        min_segment = st.slider("Minimum rooms between pillars", 1, 6, 3)
        max_segment = st.slider("Maximum rooms between pillars", 4, 10, 7)
        columns = st.slider("Grid columns", 4, 8, 6)
        if st.button("Generate new labyrinth"):
            st.session_state.route = build_route(seed, min_segment, max_segment)
            st.session_state.current_index = 0

    if "route" not in st.session_state:
        st.session_state.route = build_route(seed, min_segment, max_segment)
    if "current_index" not in st.session_state:
        st.session_state.current_index = 0

    rooms = st.session_state.route
    current_index = st.session_state.current_index
    current_index = max(0, min(current_index, len(rooms) - 1))
    st.session_state.current_index = current_index

    col1, col2, col3, col4 = st.columns(4)
    rooms_seen = rooms[current_index].rooms_seen
    pillars_found = len(pillar_summary(rooms, current_index))

    with col1:
        st.metric("Rooms visited", rooms_seen)
    with col2:
        st.metric("Pillars discovered", f"{pillars_found}/3")
    with col3:
        st.metric("Level boost", f"+{pillars_found * 10}")
    with col4:
        st.metric("Current room", rooms[current_index].label)

    if rooms_seen > 30:
        st.error(
            "You exceeded 30 rooms. The labyrinth resets you to the entrance! "
            "Regenerate a shorter path."
        )

    grid = render_grid(rooms, current_index, columns)
    st.subheader("Labyrinth map")
    st.code(grid)
    st.caption(
        "Legend: Entry 🟢 | Labyrinth ⬜ | Pillar 1 🟦 | Pillar 2 🟪 | Pillar 3 🟥 | Giratina ⭐"
    )

    control_col1, control_col2, control_col3, control_col4 = st.columns(4)
    with control_col1:
        if st.button("Step forward") and current_index < len(rooms) - 1:
            st.session_state.current_index += 1
            st.experimental_rerun()
    with control_col2:
        if st.button("Step back") and current_index > 0:
            st.session_state.current_index -= 1
            st.experimental_rerun()
    with control_col3:
        if st.button("Jump to Giratina"):
            st.session_state.current_index = len(rooms) - 1
            st.experimental_rerun()
    with control_col4:
        if st.button("Reset to entrance"):
            st.session_state.current_index = 0
            st.experimental_rerun()

    st.subheader("Pillar readings")
    if pillars_found == 0:
        st.info("No pillars visited yet. Explore to reveal the pillar inscriptions.")
    else:
        for room in pillar_summary(rooms, current_index):
            st.write(
                f"**{room.label}** — Inscription numbers: "
                f"({room.kind.split()[-1]}, {room.rooms_seen})"
            )

    st.subheader("Session notes")
    st.markdown(
        """
        - After the third pillar, the next room is Giratina's chamber.
        - If the party wanders into more than 30 rooms, the labyrinth returns them to the entrance.
        - Each pillar raises the challenge level by 10.
        """
    )
    st.caption(f"Session started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


if __name__ == "__main__":
    render_app()
