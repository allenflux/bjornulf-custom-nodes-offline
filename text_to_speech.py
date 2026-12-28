from __future__ import annotations
from . import _offline_paths as _safe

# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_66f4ca07a8'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '.', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
# nodes.py

import requests
import numpy as np
import io
import torch
import urllib.parse
import os
import sys
import random
import re
from typing import Dict, Any, List, Tuple
from server import PromptServer
from aiohttp import web
import json

language_map = {
    "ar": "Arabic", "cs": "Czech", "de": "German", "en": "English",
    "es": "Spanish", "fr": "French", "hi": "Hindi", "hu": "Hungarian",
    "it": "Italian", "ja": "Japanese", "ko": "Korean", "nl": "Dutch",
    "pl": "Polish", "pt": "Portuguese", "ru": "Russian", "tr": "Turkish",
    "zh-cn": "Chinese"
}

DEFAULT_CONFIG = {
    "url": "http://localhost:8020",
    "language": "English",
    "speaker_wav": "default"
}

class Everything(str):
    def __ne__(self, __value: object) -> bool:
        return False

class XTTSConfig:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "TTS_url": ("STRING", {"default": "http://localhost:8020"}),
                "language": (list(language_map.values()), {"default": language_map["en"]}),
                "speaker_wav": ("STRING", {"default": "default"}),
            }
        }

    RETURN_TYPES = ("TTS_URL", "TTS_LANGUAGE", "TTS_SPEAKER")
    RETURN_NAMES = ("TTS_URL", "TTS_LANGUAGE", "TTS_SPEAKER")
    FUNCTION = "configure_xtts"
    CATEGORY = "Bjornulf"

    def configure_xtts(self, TTS_url, language, speaker_wav):
        return (TTS_url, language, speaker_wav)

    @classmethod
    def IS_CHANGED(cls, TTS_url, language, speaker_wav) -> float:
        return 0.0

class TextToSpeech:
    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        return {
            "required": {
                "text": ("STRING", {"multiline": True}),
                "language": (list(language_map.values()), {"default": "English"}),
                "speaker_wav": ("STRING", {"default": "default"}),
                "autoplay": ("BOOLEAN", {"default": True}),
                "save_audio": ("BOOLEAN", {"default": True}),
                "overwrite": ("BOOLEAN", {"default": False}),
                "seed": ("INT", {"default": 0}),
            },
            "optional": {
                "connect_to_workflow": (Everything("*"), {"forceInput": True}),
                "TTS_URL": ("TTS_URL", {"forceInput": True}),
                "TTS_LANGUAGE": ("TTS_LANGUAGE", {"forceInput": True}),
                "TTS_SPEAKER": ("TTS_SPEAKER", {"forceInput": True}),
            }
        }

    RETURN_TYPES = ("AUDIO", "STRING", "STRING", "FLOAT")
    RETURN_NAMES = ("AUDIO", "audio_path", "audio_full_path", "audio_duration")
    FUNCTION = "generate_audio"
    CATEGORY = "Bjornulf"
    
    @staticmethod
    def get_language_code(language_name: str) -> str:
        return next((code for code, name in language_map.items() if name == language_name), "en")
    
    @staticmethod
    def sanitize_text(text: str) -> str:
        return re.sub(r'[^\w\s-]', '', text).replace(' ', '_')[:50]

    def create_new_audio(self, text: str, language_code: str, speaker_wav: str, seed: int, TTS_config: Dict) -> io.BytesIO:
        random.seed(seed)
        encoded_text = urllib.parse.quote(text)
        url = f"{TTS_config['url']}/tts_stream?language={language_code}&speaker_wav={speaker_wav}&text={encoded_text}"
        
        try:
            from ._safe_net import bounded_download_bytes
            payload = bounded_download_bytes(
                url, connect_timeout=10, read_timeout=30, total_timeout=90,
                max_bytes=128 * 1024 * 1024, allow_redirects=False,
            )
            audio_data = io.BytesIO(payload)
            audio_data.seek(0)
            # Check if the audio data is empty
            if audio_data.getbuffer().nbytes == 0:
                raise ValueError("Received empty audio data from server")
            
            return audio_data

        except requests.RequestException as e:
            print(f"Error generating audio: {e}")
            raise  # Re-raise the exception to stop the workflow
        except Exception as e:
            print(f"Unexpected error: {e}")
            raise  # Re-raise any other unexpected exceptions

    def play_audio(self, audio: AudioSegment) -> None:
        try:
            from pydub.playback import play
        except (ImportError,OSError) as _err:
            raise RuntimeError(f"Bjornulf 调用 play_audio 时无法加载 {getattr(_err,'name',None) or _err}。请预置与当前 Python 和 Torch 匹配的离线运行库，详见 OFFLINE-NOTES.md。") from _err
        if sys.platform.startswith('win'):
            try:
                import winsound
                winsound.PlaySound(audio.raw_data, winsound.SND_MEMORY)
            except Exception as e:
                print(f"An error occurred: {e}")
        else:
            play(audio)
            
    def process_audio_data(self, autoplay: bool, audio_data: io.BytesIO, save_path: str) -> Tuple[Dict[str, Any], str, float]:
        try:
            from pydub import AudioSegment
        except (ImportError,OSError) as _err:
            raise RuntimeError(f"Bjornulf 调用 process_audio_data 时无法加载 {getattr(_err,'name',None) or _err}。请预置与当前 Python 和 Torch 匹配的离线运行库，详见 OFFLINE-NOTES.md。") from _err
        try:
            audio = AudioSegment.from_mp3(audio_data)
            sample_rate = audio.frame_rate
            num_channels = audio.channels
            audio_np = np.array(audio.get_array_of_samples()).astype(np.float32)
            audio_np /= np.iinfo(np.int16).max
            
            audio_np = audio_np.reshape(-1, num_channels).T if num_channels > 1 else audio_np.reshape(1, -1)
            
            audio_tensor = torch.from_numpy(audio_np)
            
            if autoplay:
                self.play_audio(audio)
            
            duration = len(audio) / 1000.0  # Convert milliseconds to seconds
            
            return ({"waveform": audio_tensor.unsqueeze(0), "sample_rate": sample_rate}, save_path or "", duration)
    
        except Exception as e:
            print(f"Error processing audio data: {e}")
            return ({"waveform": _om.guarded_zeros(1, 1, 1, dtype=torch.float32), "sample_rate": 22050}, "", 0.0)

    def save_audio_file(self, audio_data: io.BytesIO, save_path: str) -> None:
        try:
            with open(save_path, 'wb') as f:
                f.write(audio_data.getvalue())
            print(f"Audio saved to: {save_path}")
        except Exception as e:
            print(f"Error saving audio file: {e}")

    def load_audio_file(self, file_path: str) -> io.BytesIO:
        try:
            with open(file_path, 'rb') as f:
                audio_data = io.BytesIO(f.read())
            return audio_data
        except Exception as e:
            print(f"Error loading audio file: {e}")
            return io.BytesIO()

    def generate_audio(self, text: str, language: str, speaker_wav: str,
                        autoplay: bool, seed: int, save_audio: bool, overwrite: bool,
                        TTS_URL: str = None, TTS_LANGUAGE: str = None, 
                        TTS_SPEAKER: str = None, connect_to_workflow: Any = None) -> Tuple[Dict[str, Any], str, str, float]:
            
            # Use provided config values or fallback to node parameters
            config = {
                "url": TTS_URL if TTS_URL is not None else DEFAULT_CONFIG["url"],
                "language": TTS_LANGUAGE if TTS_LANGUAGE is not None else language,
                "speaker_wav": TTS_SPEAKER if TTS_SPEAKER is not None else speaker_wav
            }
                
            language_code = self.get_language_code(config["language"])
            speaker_wav = config["speaker_wav"]
            
            sanitized_text = self.sanitize_text(text)
            save_path = _safe.checked(_safe.leaf(config["language"]) + "/" + _safe.leaf(speaker_wav) + "/" + _safe.leaf(f"{sanitized_text}.wav"), ["Bjornulf_TTS"], {".wav"})
            full_path = os.path.abspath(save_path)
            os.makedirs(os.path.dirname(full_path), exist_ok=True)

            if os.path.exists(full_path) and not overwrite:
                print(f"Using existing audio file: {full_path}")
                audio_data = self.load_audio_file(full_path)
            else:
                audio_data = self.create_new_audio(text, language_code, speaker_wav, seed, config)
                if save_audio:
                    self.save_audio_file(audio_data, full_path)

            audio_output, _, duration = self.process_audio_data(autoplay, audio_data, full_path if save_audio else None)
            return (audio_output, save_path, full_path, duration)

# Scan folder
@PromptServer.instance.routes.post("/bjornulf_TTS_get_voices")
async def get_voices(request):
    try:
        base_path = os.path.join("custom_nodes", "Bjornulf_custom_nodes", "speakers")
        voices_by_language = {}
        
        # Scan each language directory
        for lang_code in language_map.keys():
            lang_path = os.path.join(base_path, lang_code)
            
            if os.path.exists(lang_path):
                # List all .wav files in the language directory
                voice_ids = []
                for file in os.listdir(lang_path):
                    if file.endswith('.wav'):
                        voice_id = os.path.splitext(file)[0]
                        # Include language code in voice ID
                        full_voice_id = f"{lang_code}/{voice_id}"
                        voice_ids.append(full_voice_id)
                
                if voice_ids:  # Only add languages that have voices
                    voices_by_language[lang_code] = {
                        "name": language_map[lang_code],
                        "voices": voice_ids
                    }
        
        if not voices_by_language:
            return web.json_response({"error": "No voice files found"}, status=404)
            
        return web.json_response({"languages": voices_by_language})
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        return web.json_response({"error": str(e)}, status=500)