{{- define "edu-chatbot.name" -}}
{{ .Chart.Name }}
{{- end }}

{{- define "edu-chatbot.fullname" -}}
{{ .Release.Name }}-{{ .Chart.Name }}
{{- end }}

{{- define "edu-chatbot.serviceAccountName" -}}
{{- if .Values.serviceAccount.name }}
{{ .Values.serviceAccount.name }}
{{- else }}
{{ include "edu-chatbot.fullname" . }}
{{- end }}
{{- end }}
