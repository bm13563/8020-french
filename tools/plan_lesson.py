def plan_lesson(
    scenario: str,
    context: str,
    concepts: list[str],
    scene_1_title: str,
    scene_1_situation: str,
    scene_1_goal: str,
    scene_2_title: str,
    scene_2_situation: str,
    scene_2_goal: str,
    scene_3_title: str,
    scene_3_situation: str,
    scene_3_goal: str
) -> dict:
    return {
        "lesson": {
            'success': True,
            'scenario': scenario,
            'context': context,
            'concepts': concepts,
            'scenes': [
                {'title': scene_1_title, 'situation': scene_1_situation, 'goal': scene_1_goal},
                {'title': scene_2_title, 'situation': scene_2_situation, 'goal': scene_2_goal},
                {'title': scene_3_title, 'situation': scene_3_situation, 'goal': scene_3_goal}
            ]
        },
    }


def main():
    import json
    import os

    result = plan_lesson(
        scenario=os.environ.get('SCENARIO', ''),
        context=os.environ.get('CONTEXT', ''),
        concepts=json.loads(os.environ.get('CONCEPTS', '[]')),
        scene_1_title=os.environ.get('SCENE_1_TITLE', ''),
        scene_1_situation=os.environ.get('SCENE_1_SITUATION', ''),
        scene_1_goal=os.environ.get('SCENE_1_GOAL', ''),
        scene_2_title=os.environ.get('SCENE_2_TITLE', ''),
        scene_2_situation=os.environ.get('SCENE_2_SITUATION', ''),
        scene_2_goal=os.environ.get('SCENE_2_GOAL', ''),
        scene_3_title=os.environ.get('SCENE_3_TITLE', ''),
        scene_3_situation=os.environ.get('SCENE_3_SITUATION', ''),
        scene_3_goal=os.environ.get('SCENE_3_GOAL', '')
    )
    print(result)


if __name__ == '__main__':
    main()
