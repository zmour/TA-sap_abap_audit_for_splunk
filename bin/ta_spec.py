"""API description of this add-on, read by ta_core."""
ADDON = "TA-sap_abap_audit_for_splunk"
ROOT = "ta_sap_abap_audit_for_splunk"
STREAMS = {'sap_abap_audit_syslog': {'sourcetype': 'sap:abap:syslog',
                           'spec': {'handler': 'abap_syslog', 'url': '{url}/', 'time': 'event_time'}}}
