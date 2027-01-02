# Spannung = Thriller-Musik (Wahl des Nutzers). Beim Sprechen gehen Musik und Geräusche weich zurück
export MELODIE_ART=${MELODIE_ART:-thriller} MELODIE=${MELODIE:--14.5} MELODIE_LEISER=${MELODIE_LEISER:-11} MELODIE_PLATZ=${MELODIE_PLATZ:-12} GERAEUSCHE_LEISER=${GERAEUSCHE_LEISER:-11}
# Nutzer 01.01.2027: „Manchmal stottert der Ton“ -> in Pausen unter 1,1 s bleibt alles ruhig, weiche Übergänge
export SENKEN_HALTEN=1.1
