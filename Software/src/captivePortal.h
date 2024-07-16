
#include <WiFi.h>
#include <AsyncTCP.h>
#include "ESPAsyncWebServer.h"

class CaptiveRequestHandler : public AsyncWebHandler {
public:
  CaptiveRequestHandler() {}
  virtual ~CaptiveRequestHandler() {}

  bool canHandle(AsyncWebServerRequest *request){
    //request->addInterestingHeader("ANY");
    return true;
  }

  void handleRequest(AsyncWebServerRequest *request) {
    AsyncResponseStream *response = request->beginResponseStream("text/html");
    response->print("<!DOCTYPE html><html><head><title>Captive Portal</title>");
    response->printf("<meta http-equiv='refresh' content='0; url=http://%s/control2.htm'>", WiFi.softAPIP().toString().c_str());
    response->printf("</head><body>");
    response->print("<p>HALLO.</p>");
    response->print("</body></html>");
    request->send(response);
  }
};