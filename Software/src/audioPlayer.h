
#include <melody_player.h>
#include <melody_factory.h>

#define PIN_BUZZER 32


MelodyPlayer player(PIN_BUZZER, LOW);

 
// Setup audio player
const int timeUnit = 75;
int nNotes1 = 4;
String notes1[] = {"C5","E5","G5","C6"};
Melody melodyPowerOn = MelodyFactory.load("Power on", timeUnit, notes1, nNotes1);

String notes2[] = {"G5", "G5"};
Melody melodyBeepBeep = MelodyFactory.load("BeepBeep", timeUnit, notes2, 2);