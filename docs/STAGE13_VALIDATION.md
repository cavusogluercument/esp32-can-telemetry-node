# Stage 13 validation

CLI CSV export, session identity, nominal elapsed time, fault windows, missing data and overwrite protection tested. Fixed dashboard analog raw-value collision by separating the raw frame string from the decoded ADC value. Browser export collects displayed samples since reset; browser interaction has not been independently tested. No live CAN or physical validation. CLI files persist on disk; dashboard samples are in memory until exported. No real-time acquisition timestamps or automatic session rotation.
