from firmware.pid.pid import PID

def test_pid_output_positive():
    pid = PID(1.0, 0.1, 0.01)

    output = pid.update(
        setpoint=10,
        measured=5,
        dt=1
    )

    assert output > 0

def test_pid_output_zero_when_error_zero():
    pid = PID(1.0, 0.1, 0.01)

    output = pid.update(
        setpoint=5,
        measured=5,
        dt=1
    )

    assert output == 0

def test_anti_windup_integral_is_limited():
    pid = PID(1.0, 0.1, 0.01, integral_limit=5.0)

    for _ in range(100):
        pid.update(setpoint=10, measured=0, dt=1)

    assert pid.integral == 5.0