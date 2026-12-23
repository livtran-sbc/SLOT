# REMOVE AFTER DEPLOYED
import win32ts

def get_user():
    for s in win32ts.WTSEnumerateSessions(None):
        if s["State"] == win32ts.WTSActive:
            return "{}\{}".format(win32ts.WTSQuerySessionInformation(None, s["SessionId"], win32ts.WTSDomainName),
                                  win32ts.WTSQuerySessionInformation(None, s["SessionId"], win32ts.WTSUserName))
