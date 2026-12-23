# Monitoring

A monitor is its own top-level thread on the latest Haiku. The lead never polls and never owns a schedule. If a monitor for that cluster exists, add the job to it.

## Lead

1. Commit a brief that stands alone, because scheduled runs have no memory: job IDs, host, paths, expected runtime, runnable success checks, rules for resubmitting or stopping, approved submissions and remaining budget, files the monitor may write, and the lead's thread and environment IDs.
2. Launch `Monitor: <what>` with `t3_thread_launch`.
3. Only in the launch message, tell it to create one `schedule_task` bound to itself: every 30 minutes, or 60 for jobs longer than a day. Never put this in the brief. It gets re-read each tick and creates duplicate schedules and jobs.
4. The scheduled prompt says: "Do not create, change or delete any schedule except to delete this one when all work has ended."

## Each tick

1. Read the brief and last status line. Check the scheduler, then logs, then outputs. Leaving the queue is not success.
2. Before submitting, check the queue and recorded job IDs so nothing runs twice.
3. Append one status line in the user's time zone.
4. Message the lead (`t3_thread_send`, `mode: "queue"`) only when work ended and its output was inspected, a run failed for good, or a human is needed. Otherwise send nothing.

Fix and resubmit only within the brief's rules. Hand code changes and scientific questions to the lead. If a login expires, use the question tool with the exact command and machine.

## End

Delete the schedule, confirm with `list_scheduled_tasks`, send one summary with links, and settle the thread.
