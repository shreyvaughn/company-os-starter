# Failure handling

First run reports a blocked or failed task to the owner with evidence. For a recurring run, define a detectable signal, owner, alert destination, retry limit, and run receipt. `investigate-failure` may propose a repair and test it locally. Human review is required before deployment or production change. Monitoring is not active until a signal and delivery test succeed.
