from subjects import STREAMS, STREAM_PROFILES

WEIGHTS = {
    "interests": 30,
    "academics": 25,
    "skills": 20,
    "activities": 15,
    "career": 10
}

UNSURE_VALUES = {"Not sure yet", "Still exploring"}


def _match_score(selected, relevant):
    """Return a 0-100 overlap score. Missing/unsure answers stay neutral."""
    selected = [item for item in selected if item not in UNSURE_VALUES]
    if not selected:
        return 50
    matches = sum(1 for item in selected if item in relevant)
    return round((matches / len(selected)) * 100)


def _academic_score(marks, relevant_subjects):
    values = [
        marks[subject]
        for subject in relevant_subjects
        if subject in marks and marks[subject] is not None
    ]
    if not values:
        return 50
    return round(sum(values) / len(values))


def calculate_recommendations(profile):
    results = []

    for stream_name, mapping in STREAM_PROFILES.items():
        components = {
            "interests": _match_score(profile["interests"], mapping["interests"]),
            "academics": _academic_score(profile["marks"], mapping["academic_subjects"]),
            "skills": _match_score(profile["skills"], mapping["skills"]),
            "activities": _match_score(profile["activities"], mapping["activities"]),
            "career": _match_score(
                [profile["career"]] if profile["career"] else [],
                mapping["careers"]
            )
        }

        total = round(sum(
            components[key] * WEIGHTS[key] / 100
            for key in WEIGHTS
        ))

        reasons = []
        if components["interests"] >= 60:
            reasons.append("Your selected interests overlap with areas commonly explored in this stream.")
        if components["academics"] >= 70:
            reasons.append("Your entered marks show a relative academic foundation in subjects connected with this stream.")
        if components["skills"] >= 60:
            reasons.append("Some of the skills you selected are useful in learning areas associated with this stream.")
        if components["activities"] >= 60:
            reasons.append("The activities you enjoy have connections with this stream.")
        if components["career"] >= 60:
            reasons.append("Your future career interests connect with possible pathways from this stream.")
        if not reasons:
            reasons.append("Your answers show limited or mixed overlap so far. Explore the subjects and pathways before deciding.")

        results.append({
            "stream": stream_name,
            "score": total,
            "components": components,
            "reasons": reasons,
            "summary": STREAMS[stream_name]["description"],
            "subjects": STREAMS[stream_name]["subjects"],
            "careers": STREAMS[stream_name]["careers"]
        })

    return sorted(results, key=lambda item: item["score"], reverse=True)


def get_guidance(profile, results):
    answered_categories = [
        any(item not in UNSURE_VALUES for item in profile["interests"]),
        any(item not in UNSURE_VALUES for item in profile["skills"]),
        any(item not in UNSURE_VALUES for item in profile["activities"]),
        profile["career"] not in UNSURE_VALUES
    ]
    exploration_mode = sum(answered_categories) <= 1

    next_steps = [
        "Read about the actual subjects offered by your school in each stream.",
        "Talk to teachers and students who are currently studying those subjects.",
        "Look up two or three courses or careers connected with the subjects you find interesting.",
        "Discuss your options with your family and a teacher before making a final choice."
    ]

    if exploration_mode:
        next_steps.insert(
            0,
            "Try the stream explorer below and note which subjects make you curious."
        )
    else:
        next_steps.insert(
            0,
            f"Investigate {results[0]['stream']} first, but compare it with the other two streams."
        )

    return {
        "exploration_mode": exploration_mode,
        "next_steps": next_steps
    }
