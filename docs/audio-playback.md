# Local audio playback and text-to-speech

Tested on CAM2, QianNiao FH8616, firmware 20250721.1640, on 2026-12-04.

## Built-in audio player

The firmware includes /app/abin/playaudio (206,500 bytes), which identifies itself as playaudio v2. Factory AAC resources are stored under /app/res/wav, including English and Chinese voice prompts and alarm sounds.

The following command audibly played the built-in greeting:

```sh
/app/abin/playaudio /app/res/wav/en/welcome.aac
```

The player initialized the Fullhan audio output with 16-bit samples at 8000 Hz. Passing --help did not display usage; it attempted playback instead. An end-of-file ADTS header warning was observed after the greeting, but playback was audible.

## Custom audio

On a Windows PC with FFmpeg installed, generate a two-second 440 Hz tone:

```powershell
ffmpeg -f lavfi -i "sine=frequency=440:duration=2" -af "volume=0.3" -ar 8000 -ac 1 -c:a aac -b:a 24k -f adts -y test.aac
```

Transfer the file using an existing authorized SSH connection. The following Windows PowerShell example uses placeholders for the owner's private key and camera address; run it from the directory containing the file. The camera lacks an SCP executable, so cmd.exe binary-safe input redirection is used.

```powershell
cmd.exe /c 'ssh -T -i "PATH_TO_KEY" -p 2222 root@CAMERA_IP "cat > /tmp/test.aac" < "test.aac"'
```

In the camera shell:

```sh
/app/abin/playaudio /tmp/test.aac
```

The custom tone was audibly confirmed. Tested format: AAC in ADTS, mono, 8000 Hz, requested encoder bitrate 24 kbit/s.

## Text-to-speech

Windows PowerShell 5.1 and System.Speech can generate a spoken WAV locally:

```powershell
Add-Type -AssemblyName System.Speech
$tts = New-Object System.Speech.Synthesis.SpeechSynthesizer
$tts.SetOutputToWaveFile("$env:USERPROFILE\Desktop\voice.wav")
$tts.Speak("Hello, world! I'm a six-dollar security camera, and yes, I can run DOOM!")
$tts.Dispose()
ffmpeg -hide_banner -i "$env:USERPROFILE\Desktop\voice.wav" -ar 8000 -ac 1 -c:a aac -b:a 24k -f adts -y "$env:USERPROFILE\Desktop\voice.aac"
cmd.exe /c 'ssh -T -i "PATH_TO_KEY" -p 2222 root@CAMERA_IP "cat > /tmp/voice.aac" < "%USERPROFILE%\Desktop\voice.aac"'
```

```sh
/app/abin/playaudio /tmp/voice.aac
```

Successful audible speech playback was reported by the experimenter. Speech synthesis runs on the PC, not on the camera. The camera decodes and plays the generated AAC locally. No cloud API or firmware modification was needed for this workflow.

## Limits

This experiment establishes local speaker playback, not sound-source localization, automatic PTZ movement toward sound, or full-duplex live talkback. Other codecs, sample rates, volume controls and concurrent audio behavior have not been systematically tested. Use only on devices you own or have permission to control. Public interactive playback would require moderation, rate limiting and volume safeguards.
