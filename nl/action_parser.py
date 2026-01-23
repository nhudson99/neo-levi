"""Action parsing from AI responses."""

import json
import re
from typing import List, Dict, Optional


def parse_actions_from_response(text: str) -> List[Dict]:
    """
    Parse action markers from AI response text.
    
    AI can emit actions in the response using JSON markers:
    <action type="CREATE_TASK" title="..." description="..."></action>
    <action type="TODO_LIST" task_id="..." items='[{"title": "...", "status": "..."}]'></action>
    <action type="EXECUTE_COMMAND" command="..."></action>
    <action type="UPDATE_TODO" task_id="..." todo_id="..." status="completed|in_progress|pending"></action>
    <action type="COMPLETE_TASK" task_id="..."></action>
    
    Returns list of action dicts with 'name' and 'params'.
    """
    actions = []
    
    # Match <action type="..." ...></action>
    pattern = r'<action\s+type="([^"]+)"\s+([^>]*)></action>'
    matches = re.finditer(pattern, text, re.IGNORECASE)
    
    for match in matches:
        action_type = match.group(1)
        attrs_str = match.group(2)
        
        # Parse attributes - handle both single and double quotes
        params = {}
        
        # First try to extract 'items' parameter with single quotes (for JSON)
        items_match = re.search(r"items='([^']*)'", attrs_str)
        if items_match:
            items_json = items_match.group(1)
            try:
                params['items'] = json.loads(items_json)
            except json.JSONDecodeError:
                params['items'] = []
            # Remove items from attrs_str to avoid double-parsing
            attrs_str = re.sub(r"items='[^']*'", "", attrs_str)
        
        # Parse other attributes (title, description, task_id, etc.)
        attr_pattern = r'(\w+)="([^"]*)"'
        for attr_match in re.finditer(attr_pattern, attrs_str):
            key = attr_match.group(1)
            value = attr_match.group(2)
            params[key] = value
        
        if action_type == "CREATE_TASK":
            actions.append({
                "name": "CREATE_TASK",
                "params": {
                    "title": params.get("title", "Untitled Task"),
                    "description": params.get("description", ""),
                }
            })
        elif action_type == "TODO_LIST":
            actions.append({
                "name": "TODO_LIST",
                "params": {
                    "task_id": params.get("task_id", ""),
                    "items": params.get("items", []),
                }
            })
        elif action_type == "EXECUTE_COMMAND":
            actions.append({
                "name": "EXECUTE_COMMAND",
                "params": {
                    "command": params.get("command", ""),
                }
            })
        elif action_type == "UPDATE_TODO":
            actions.append({
                "name": "UPDATE_TODO",
                "params": {
                    "task_id": params.get("task_id", ""),
                    "todo_id": params.get("todo_id", ""),
                    "status": params.get("status", ""),
                }
            })
        elif action_type == "COMPLETE_TASK":
            actions.append({
                "name": "COMPLETE_TASK",
                "params": {
                    "task_id": params.get("task_id", ""),
                }
            })
    
    return actions


def extract_clean_text(text: str) -> str:
    """Remove action markers from text."""
    return re.sub(r'<action\s+[^>]*></action>', '', text, flags=re.IGNORECASE).strip()
