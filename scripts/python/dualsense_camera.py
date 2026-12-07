"""Local ONVIF PTZ control using a Bluetooth PS5 DualSense."""
import argparse
import getpass
import time
from xml.sax.saxutils import escape
import pygame
from pygame._sdl2 import controller
import requests
from requests.auth import HTTPDigestAuth

SPEED = 0.3
DEADZONE = 0.15
session = requests.Session()
URL = None
PROFILE = None

def soap(action, content):
    body = f'''<?xml version="1.0"?>
<s:Envelope xmlns:s="http://www.w3.org/2003/05/soap-envelope"
 xmlns:tptz="http://www.onvif.org/ver20/ptz/wsdl"
 xmlns:tt="http://www.onvif.org/ver10/schema">
 <s:Body>{content}</s:Body></s:Envelope>'''
    response = session.post(URL, data=body.encode(), headers={'Content-Type': f'application/soap+xml; charset=utf-8; action="http://www.onvif.org/ver20/ptz/wsdl/{action}"'}, timeout=1)
    response.raise_for_status()
    if 'Fault>' in response.text:
        raise RuntimeError(response.text)

def move(x,y):
    soap('ContinuousMove', f'<tptz:ContinuousMove><tptz:ProfileToken>{PROFILE}</tptz:ProfileToken><tptz:Velocity><tt:PanTilt x="{x:.2f}" y="{y:.2f}"/></tptz:Velocity><tptz:Timeout>PT1S</tptz:Timeout></tptz:ContinuousMove>')

def stop():
    soap('Stop', f'<tptz:Stop><tptz:ProfileToken>{PROFILE}</tptz:ProfileToken><tptz:PanTilt>true</tptz:PanTilt><tptz:Zoom>true</tptz:Zoom></tptz:Stop>')

def home(save=False):
    action = 'SetHomePosition' if save else 'GotoHomePosition'
    soap(action, f'<tptz:{action}><tptz:ProfileToken>{PROFILE}</tptz:ProfileToken></tptz:{action}>')
    print('[HOME] SetHomePosition accepted' if save else '[HOME] GotoHomePosition accepted', flush=True)

def main():
    global URL, PROFILE
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', required=True, help='Camera IP address or hostname')
    parser.add_argument('--port', type=int, default=6688)
    parser.add_argument('--profile', default='PROFILE_000')
    parser.add_argument('--username', required=True)
    args = parser.parse_args()
    URL = f'http://{args.host}:{args.port}/onvif/ptz_service'
    PROFILE = escape(args.profile)
    session.auth = HTTPDigestAuth(args.username, getpass.getpass('Camera password: '))
    pygame.init()
    pygame.joystick.init()
    if not pygame.joystick.get_count():
        pygame.quit()
        raise SystemExit('Controller not found. Connect DualSense first.')
    joy = pygame.joystick.Joystick(0)
    joy.init()
    controller.init()
    pad = controller.Controller(0) if controller.is_controller(0) else None
    if pad is None:
        print('SDL mapping unavailable; using DualSense raw buttons 0 (Cross), 3 (Triangle).')
    print('Camera:', args.host)
    print('Connected:', joy.get_name())
    print('Left stick / D-pad: PTZ. Triangle: save HOME. Cross: return HOME. Ctrl+C: exit.')
    moving = False
    previous = (False, False)
    last_logged = None
    try:
        while True:
            for event in pygame.event.get():
                if event.type == pygame.JOYDEVICEREMOVED:
                    return
            x, y = joy.get_axis(0), -joy.get_axis(1)
            x = x if abs(x) > DEADZONE else 0
            y = y if abs(y) > DEADZONE else 0
            if joy.get_numhats():
                hx, hy = joy.get_hat(0)
                if hx or hy:
                    x, y = hx, hy
            if pad:
                dx = int(pad.get_button(pygame.CONTROLLER_BUTTON_DPAD_RIGHT)) - int(pad.get_button(pygame.CONTROLLER_BUTTON_DPAD_LEFT))
                dy = int(pad.get_button(pygame.CONTROLLER_BUTTON_DPAD_UP)) - int(pad.get_button(pygame.CONTROLLER_BUTTON_DPAD_DOWN))
                if dx or dy:
                    x, y = dx, dy
                buttons = (bool(pad.get_button(pygame.CONTROLLER_BUTTON_Y)), bool(pad.get_button(pygame.CONTROLLER_BUTTON_A)))
            else:
                buttons = (bool(joy.get_button(3)), bool(joy.get_button(0)))
            save, go = (buttons[i] and not previous[i] for i in range(2))
            previous = buttons
            if save or go:
                if moving:
                    stop()
                    print('[PTZ] STOP', flush=True)
                    moving = False
                    last_logged = None
                try:
                    home(save=save)
                except (requests.RequestException, RuntimeError) as exc:
                    print('HOME request failed:', exc)
                time.sleep(0.15)
                continue
            if x or y:
                moving = True
                pan, tilt = x*SPEED, y*SPEED
                move(pan, tilt)
                direction = ' '.join(filter(None, ['RIGHT' if x > 0 else 'LEFT' if x < 0 else '', 'UP' if y > 0 else 'DOWN' if y < 0 else '']))
                key = (direction, round(pan, 1), round(tilt, 1))
                if key != last_logged:
                    print(f'[PTZ] {direction:12} Pan: {pan:+.2f} Tilt: {tilt:+.2f}', flush=True)
                    last_logged = key
            elif moving:
                stop()
                print('[PTZ] STOP', flush=True)
                moving = False
                last_logged = None
            time.sleep(0.15)
    except KeyboardInterrupt:
        pass
    except (requests.RequestException, RuntimeError, pygame.error) as exc:
        print('Control error:', exc)
    finally:
        if moving:
            try:
                stop()
            except Exception as exc:
                print('Stop request failed:', exc)
        pygame.quit()
        session.close()

if __name__ == '__main__':
    main()
