function send(id,value,min_time_transmit,elem) {
    var now = new Date().getTime();
    if (elem.sendTimeout)
    {
       clearTimeout(elem.sendTimeout);
       elem.sendTimeout = null;
    }
    if (ws.readyState !== WebSocket.OPEN) {
      return;
    }
    if(elem.lastSend === undefined || now - elem.lastSend >= min_time_transmit) {
        if (ws.bufferedAmount>0)
        {
          elem.lastId = id;
          elem.lastValue = value;
          elem.sendTimeout = setTimeout(function send_trafficjam() {
            elem.sendTimeout = null;
            send(elem.lastId,elem.lastValue,min_time_transmit,elem);
          }, min_time_transmit);
        }
        else
        {
          try {
            ws.send(id + value + '\n');
            console.log('Sent: ' + id + value + '\n')
            elem.lastSend = new Date().getTime();
            return;
          } catch(e) {
            console.log(e);
          }
        }
    }
    else
    {
        elem.lastValue = value;
        elem.lastId = id;
        var ms = elem.lastSend !== undefined ? min_time_transmit - (now - elem.lastSend) : min_time_transmit;
        if(ms < 0)
            ms = 0;
        elem.sendTimeout = setTimeout(function send_waittransmit() {
            elem.sendTimeout = null;
            send(elem.lastId,elem.lastValue,min_time_transmit,elem);
        }, ms);
    }
}

var retransmitInterval;
const connectiondisplay= document.getElementById('connectiondisplay');
const WS_URL = "ws://" + window.location.host + ":81/ws";
var ws;

function processMessage(message) 
{
    console.log(message);
}

/* Placeholder, will be overloaded in other pages probably */
function onPageOpen()
{

}

function connect_ws() {
  ws = new WebSocket(WS_URL);
  
  ws.onopen = function() {
    connectiondisplay.textContent = "Connected";
    retransmitInterval=setInterval(function ws_onopen_ping() {
      if (ws.bufferedAmount == 0)
      {
        ws.send("0");
      }
    }, 1000);
    onPageOpen();
  };

  ws.onclose = function() {
    if (checkConnectionInterval)
    {
      connectiondisplay.textContent = "Disconnected";
    }
    else
    {
      connectiondisplay.textContent = "Disconnected. Another client is active, refresh to continue";
    }

    if (retransmitInterval)    
    {        
      clearInterval(retransmitInterval);        
      retransmitInterval = null;     
    }
  };

  ws.onmessage = function (message) {
    console.log(message)
    if (typeof message.data === "string") {
      if (message.data === "CLOSE")
      {
        if (checkConnectionInterval)
        {        
          clearInterval(checkConnectionInterval);
          checkConnectionInterval= null;     
        }
      }
      else
      {
        connectiondisplay.textContent = message.data;
        processMessage(message);
      }
    }
  };
}

connect_ws();

var checkConnectionInterval = setInterval(function check_connection_interval() {
  if (ws.readyState == WebSocket.CLOSED) {
    connectiondisplay.textContent = "Reconnecting ...";
    connect_ws();
  }
}, 5000);
