
#include <AccelStepper.h>

// ================= PIN CONFIGURATION =================

#define PAN_STEP  12
#define PAN_DIR   13

#define TILT_STEP 3
#define TILT_DIR  6

#define EN_PIN    8

// ================= MOTOR CONFIGURATION =================

#define MOTOR_STEPS 3200

#define MAX_SPEED 800
#define ACCELERATION 300

#define WATCHDOG_TIMEOUT 2000UL

// ================= MOTOR OBJECTS =================

AccelStepper pan(AccelStepper::DRIVER, PAN_STEP, PAN_DIR);
AccelStepper tilt(AccelStepper::DRIVER, TILT_STEP, TILT_DIR);

// ================= SYSTEM STATE =================

bool armed = false;
unsigned long lastPingTime = 0;

String inputLine = "";

// ================= SAFETY FUNCTIONS =================

void enableDrivers() {
  digitalWrite(EN_PIN, LOW);
}

void disableDrivers() {
  digitalWrite(EN_PIN, HIGH);
}

void stopMotors() {
  pan.moveTo(pan.currentPosition());
  tilt.moveTo(tilt.currentPosition());

  armed = false;
  disableDrivers();
}

void armSystem() {
  lastPingTime = millis();
  enableDrivers();
  armed = true;

  Serial.println("OK ARMED");
}

// ================= COMMAND HANDLER =================

void processCommand(String command) {
  command.trim();

  if (command == "HELLO") {
    Serial.println("AIMEYE READY");
  }

  else if (command == "PING") {
    lastPingTime = millis();
    Serial.println("PONG");
  }

  else if (command == "ARM") {
    armSystem();
  }

  else if (command == "DISARM" || command == "S") {
    stopMotors();
    Serial.println("OK STOPPED");
  }

  else if (command == "POS") {
    Serial.print("PAN ");
    Serial.print(pan.currentPosition());

    Serial.print(" TILT ");
    Serial.println(tilt.currentPosition());
  }

  else if (command.startsWith("MOVE ")) {

    if (!armed) {
      Serial.println("ERR DISARMED");
      return;
    }

    char axis;
    long steps;

    int parsed = sscanf(
      command.c_str(),
      "MOVE %c %ld",
      &axis,
      &steps
    );

    if (parsed != 2) {
      Serial.println("ERR INVALID MOVE");
      return;
    }

    if (steps < -100000L || steps > 100000L) {
      Serial.println("ERR LIMIT");
      return;
    }

    if (axis == 'A') {
      pan.moveTo(steps);
      Serial.println("OK PAN");
    }

    else if (axis == 'Y') {
      tilt.moveTo(steps);
      Serial.println("OK TILT");
    }

    else {
      Serial.println("ERR UNKNOWN AXIS");
    }
  }

  else {
    Serial.println("ERR UNKNOWN COMMAND");
  }
}

// ================= SETUP =================

void setup() {
  Serial.begin(115200);

  pinMode(EN_PIN, OUTPUT);
  disableDrivers();

  pan.setMaxSpeed(MAX_SPEED);
  pan.setAcceleration(ACCELERATION);

  tilt.setMaxSpeed(MAX_SPEED);
  tilt.setAcceleration(ACCELERATION);

  armed = false;

  Serial.println("AIMEYE CONTROLLER");
  Serial.println("READY - DISARMED");
}

// ================= MAIN LOOP =================

void loop() {

  // Read serial commands
  while (Serial.available()) {

    char c = Serial.read();

    if (c == '\n') {
      processCommand(inputLine);
      inputLine = "";
    }

    else if (c != '\r') {
      if (inputLine.length() < 80) {
        inputLine += c;
      }
      else {
        inputLine = "";
        Serial.println("ERR LINE TOO LONG");
      }
    }
  }

  // Communication watchdog
  if (armed &&
      millis() - lastPingTime > WATCHDOG_TIMEOUT) {

    stopMotors();
    Serial.println("ERR WATCHDOG - DISARMED");
  }

  // Run motors only when armed
  if (armed) {
    pan.run();
    tilt.run();
  }
}
