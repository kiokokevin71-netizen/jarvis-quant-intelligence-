// Jarvis Quant Intelligence — MT4 adapter scaffold.
// IMPORTANT: This EA is not enabled for live trading and is not production certified.
// It polls a customer-local bridge. Add the bridge URL to MT4 Tools > Options > Expert Advisors > Allow WebRequest.
#property strict

input string BridgeBaseUrl = "http://127.0.0.1:8765";
input string BridgeToken = "PASTE_CUSTOMER_INSTALLATION_TOKEN";
input int PollSeconds = 2;
input int MaxSlippagePoints = 20;
input double LocalMaxLots = 0.01;
input bool DemoAccountsOnly = true;

int OnInit()
{
   if(StringLen(BridgeToken) < 32 || BridgeToken == "PASTE_CUSTOMER_INSTALLATION_TOKEN")
   {
      Print("Jarvis: configure the unique installation token first.");
      return(INIT_PARAMETERS_INCORRECT);
   }
   EventSetTimer(MathMax(1, PollSeconds));
   Print("Jarvis MT4 adapter initialized. Confirm demo account before use.");
   return(INIT_SUCCEEDED);
}

void OnDeinit(const int reason) { EventKillTimer(); }

void OnTimer()
{
   if(DemoAccountsOnly && !IsDemo())
   {
      Print("Jarvis: live account detected; this adapter is demo-only.");
      return;
   }
   // Queue polling endpoint is intentionally not wired until the MT4 command
   // schema, signature verification and local risk checks are completed.
   // No OrderSend call is made by this scaffold.
}

void OnTick()
{
   // Market-data heartbeat implementation is pending authenticated schema tests.
}
