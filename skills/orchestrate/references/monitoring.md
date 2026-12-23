# Monitoring

Monitors run in their own top-level thread on the latest Claude Haiku. Lead threads never poll and never own a schedule.

If a monitor thread for that cluster already exists, add the job to it instead of starting a second one. KD wants one central monitor, not one per experiment.

## Lead: start the monitor

1. Write and commit a brief. A scheduled run starts with no memory, so the brief must stand alone:
   - job IDs, host, log and output paths, expected runtime
   - what success looks like, as checks that can be run
   - decisions already made: when to resubmit, extend or stop
   - submissions KD already approved, and the budget left
   - files the monitor may write
   - lead thread ID and environment ID
2. Launch it with `t3_thread_launch`, titled `Monitor: <what>`, on the latest Haiku.
3. In the launch message only, tell it to create one `schedule_task` bound to its own thread. Default interval is 30 minutes. Use 60 for jobs longer than a day.
4. Put this line in the scheduled prompt: "Do not create, change or delete any schedule except to delete this one when all work has ended."

Schedule creation stays out of the brief. A brief that contained it was re-read on every tick, which created 12 schedules and submitted one job array twice.

## Monitor: each tick

1. Read the brief and the last status line.
2. Check the scheduler, then the log tail, then the output files. A job leaving the queue does not mean it succeeded.
3. Before any submission, check the queue and the recorded job IDs so the same job is never submitted twice.
4. Append one status line to the status file. Use Eastern time.
5. If nothing ended and nothing broke, stop there. Send no message.

Message the lead with `t3_thread_send` (`mode: "queue"`) only when work finished and its output was inspected, a run failed for good, or a human is needed. Say what happened, the evidence, and the next step.

A monitor may fix and resubmit within the rules in the brief. It hands code changes and scientific questions to the lead, because Haiku should not decide those.

## Logins

When SSH, Duo or a token expires, use the question tool. Give KD the exact command and the machine to run it on. Resume after they answer.

## Finish

Delete the schedule with `delete_scheduled_task`, confirm with `list_scheduled_tasks`, send the lead one final summary with links, and settle the thread.
