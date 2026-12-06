# System manager
Owns synchronized fault flags and supervisor cycle count. APIs are task-context only. Start once from app_main. Missing drivers are deliberately flagged as degraded; a task creation failure is fatal. No peripheral access or watchdog supervision is implemented yet.
