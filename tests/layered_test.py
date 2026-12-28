import os,sys,pathlib,tempfile,types,runpy,traceback
from PySide6.QtWidgets import QApplication,QMessageBox,QDialog,QListWidget,QDialogButtonBox
from PySide6.QtCore import QTimer,Qt
class AudioUtilities:
 @staticmethod
 def GetDeviceEnumerator():raise RuntimeError('No Windows MMDevice in test')
 @staticmethod
 def GetAllDevices(**kwargs):return []
 @staticmethod
 def GetAllSessions():return []
 @staticmethod
 def GetSpeakers():return None
 @staticmethod
 def GetMicrophone():return None
pycaw=types.ModuleType('pycaw');mod=types.ModuleType('pycaw.pycaw');mod.AudioUtilities=AudioUtilities;mod.IAudioMeterInformation=types.SimpleNamespace(_iid_=None)
utils=types.ModuleType('pycaw.utils');utils.AudioDevice=lambda *a:None;utils.AudioSession=lambda *a:None
sys.modules.update({'pycaw':pycaw,'pycaw.pycaw':mod,'pycaw.utils':utils,'comtypes':types.SimpleNamespace(CLSCTX_ALL=23)})
mido=types.ModuleType('mido');mido.set_backend=lambda *a:None;mido.get_input_names=lambda:[];mido.get_output_names=lambda:[]
pygame=types.ModuleType('pygame');pygame.mixer=types.SimpleNamespace(init=lambda **k:None,set_num_channels=lambda n:None,get_init=lambda:None,get_busy=lambda:False)
sdl=types.ModuleType('pygame._sdl2');sdl.audio=types.SimpleNamespace(get_audio_device_names=lambda capture:[])
sys.modules.update({'mido':mido,'pygame':pygame,'pygame._sdl2':sdl})
class Volume:
 def __init__(self,gain):self.gain=gain;self.muted=False;self.writes=[]
 def GetMasterVolume(self):return self.gain
 def GetMasterVolumeLevelScalar(self):return self.gain
 def GetMute(self):return self.muted
 def SetMasterVolume(self,v,c):self.gain=v;self.writes.append(('volume',v))
 def SetMasterVolumeLevelScalar(self,v,c):self.gain=v;self.writes.append(('endpoint-volume',v))
 def SetMute(self,v,c):self.muted=v;self.writes.append(('mute',v))
class Process:
 def __init__(self,name):self.n=name
 def name(self):return self.n+'.exe'
 def exe(self):return 'C:\\Program Files\\'+self.n+'\\'+self.name()
class Session:
 def __init__(self,name,pid,inst,vol,active=True):
  self.ProcessId=pid;self.Process=Process(name);self.InstanceIdentifier=inst;self.SimpleAudioVolume=vol;self.State=1 if active else 0
def endpoint(id,name,flow=0):
 d=types.SimpleNamespace(id=id,FriendlyName=name,EndpointVolume=Volume(.9))
 return {'id':id,'name':name,'state':1,'device':d,'flow':flow}
media=endpoint('media-id','SteelSeries Sonar - Media')
game=endpoint('game-id','SteelSeries Sonar - Gaming')
mic=endpoint('mic-id','SteelSeries Sonar - Mic',1)
def key(r):return r['name']+' ['+r['id']+']'
scan={'records':[media,game,mic],'errors':[],'active':{key(r):r['device'] for r in (media,game,mic)},'capture_ids':{'mic-id'},'complete':{0,1}}
opera=Volume(.25);chrome=Volume(.8);spotify=Volume(.5);other=Volume(.6);outside=Volume(.4);fallback=Volume(.9);own=Volume(.7)
op=Session('opera',101,'opera-1',opera);ch=Session('chrome',102,'chrome-1',chrome);sp=Session('spotify',103,'spotify-1',spotify)
cg=Session('chrome',104,'chrome-2',other);out=Session('discord',105,'discord-1',outside);fb=Session('unknown',106,'fallback',fallback);me=Session('Freddy',os.getpid(),'self',own)
live=[('media-id',media['name'],op),('media-id',media['name'],ch),('media-id',media['name'],sp),('game-id',game['name'],cg),('game-id',game['name'],out),('default','Default playback endpoint',fb),('media-id',media['name'],me)]
original=QApplication.exec
preview=pathlib.Path('../../Freddy-Independent-Master-Preview.png').resolve()
def run_loop(self):
 def check():
  try:
   w=next(w for w in QApplication.topLevelWidgets() if type(w).__name__=='Studio')
   assert w.isVisible() and len(w.visible_mixer_ids())==6
   env=w.refresh_group_sessions.__func__.__globals__;cfg=env['cfg'];w.timer.stop();w.rgb_timer.stop();w.group_timer.stop();w.app_drawer_timer.stop()
   # Actual previous HUD and page startup/navigation preserved.
   w.hud_toggle.setChecked(False);w.hud_toggle.setChecked(True);w.nav_buttons[14][0].click();assert w.stack.currentIndex()==14
   w.nav_buttons[0][0].click();assert w.stack.currentIndex()==0
   env['enumerate_windows_endpoints']=lambda:scan
   env['enumerate_render_sessions']=lambda:(list(live),'Fixture render endpoints')
   w.refresh_audio_endpoints()
   idx=w.visible_mixer_ids()[2];route=cfg['faders'][str(idx)];route['device']=key(media);w.fill_combo(w.strips[idx][0],key(media))
   w.refresh_group_sessions(apply_new=False)
   opid=env['session_identity'](op)[0];chid=env['session_identity'](ch)[0];spid=env['session_identity'](sp)[0];outid=env['session_identity'](out)[0]
   assert w.channel_apps_endpoint(idx)=='media-id'
   w.group_widgets[idx].click()
   assert w.channel_apps_visible() and w.app_drawer_channel==idx and len(w.app_drawer_rows)==3
   assert all(k[0]=='media-id' for k in w.app_drawer_rows)
   w.app_drawer_rows[('media-id',opid)][1].setValue(34);assert opera.gain==.34 and chrome.gain==.8 and spotify.gain==.5 and other.gain==.6
   w.app_drawer_rows[('media-id',chid)][3].click();assert chrome.muted and not other.muted and not opera.muted
   writes=sum(len(v.writes) for v in (opera,chrome,spotify,other,outside,fallback,own))
   w.refresh_channel_apps();assert sum(len(v.writes) for v in (opera,chrome,spotify,other,outside,fallback,own))==writes
   # A stale session identity must not be retargeted after a refresh.
   oldtoken=w.app_drawer_rows[('media-id',opid)][0];op.InstanceIdentifier='opera-new'
   assert not w.apply_channel_app_action(oldtoken,'volume',10);assert opera.gain==.34
   assert not fallback.writes and not own.writes and not outside.writes
   # Set group mode retaining saved membership. Same executable on another output is a distinct row.
   cfg['app_group_assignments']={opid:{'name':'opera.exe','channel':idx},chid:{'name':'chrome.exe','channel':idx}}
   w.app_group_mode='Alongside endpoints';w.update_group_strips();w.refresh_channel_apps()
   assert w.app_drawer_manage_button.isVisible() and not w.app_drawer_mode_button.isVisible()
   assert set(w.app_drawer_rows)=={('media-id',opid),('media-id',chid),('game-id',chid)}
   # Separate group master and app source gain. Source edits never move the main fader.
   assert w.group_volume_state(idx)[0]==100
   w.sync_fader_readback(idx,100)
   w.app_drawer_rows[('media-id',opid)][1].setValue(20)
   assert opera.gain==.2 and chrome.gain==.8 and w.group_volume_state(idx)[0]==100 and w.strips[idx][1].value()==100
   w.volume(idx,50)
   assert w.group_volume_state(idx)[0]==50 and w.strips[idx][1].value()==50
   assert abs(opera.gain-.1)<.001 and chrome.gain==.4 and other.gain==.3
   w.app_drawer_rows[('media-id',opid)][1].setValue(80)
   assert opera.gain==.4 and chrome.gain==.4 and other.gain==.3 and w.group_volume_state(idx)[0]==50
   w.volume(idx,0);assert opera.gain==chrome.gain==other.gain==0
   w.app_drawer_rows[('media-id',opid)][1].setValue(70);assert opera.gain==0 and w.group_volume_state(idx)[0]==0
   w.volume(idx,100);assert opera.gain==.7 and chrome.gain==.8 and other.gain==.6
   w.app_drawer_rows[('media-id',opid)][1].setValue(34);assert opera.gain==.34
   # External volume change is observed without writing and does not move master.
   n=len(chrome.writes);chrome.gain=.55;w.refresh_channel_apps()
   assert len(chrome.writes)==n and w.group_volume_state(idx)[0]==100 and w.app_drawer_rows[('media-id',chid)][1].value()==55
   w.app_drawer_rows[('media-id',chid)][1].setValue(80);assert chrome.gain==.8
   w.app_drawer_rows[('game-id',chid)][1].setValue(71);assert other.gain==.71 and chrome.gain==.8
   w.app_drawer_rows[('media-id',opid)][1].setValue(25);assert opera.gain==.25 and chrome.gain==.8
   # Test the real modal membership selection via its buttons.
   def select_apps():
    dlg=next(d for d in QApplication.topLevelWidgets() if isinstance(d,QDialog) and d.isVisible() and d.windowTitle().startswith('Manage applications'))
    lst=dlg.findChild(QListWidget)
    for n in range(lst.count()):
     item=lst.item(n)
     if item.data(Qt.UserRole)==spid:item.setCheckState(Qt.Checked)
     if item.data(Qt.UserRole)==chid:item.setCheckState(Qt.Unchecked)
    dlg.findChild(QDialogButtonBox).button(QDialogButtonBox.Save).click()
   before=(opera.gain,chrome.gain,other.gain,spotify.gain);QTimer.singleShot(30,select_apps);w.app_drawer_manage_button.click()
   assert set(w.channel_app_ids(idx))=={opid,spid};assert before==(opera.gain,chrome.gain,other.gain,spotify.gain)
   assert set(w.app_drawer_rows)=={('media-id',opid),('media-id',spid)}
   w.app_drawer_rows[('media-id',spid)][3].click();assert spotify.muted and not opera.muted;assert chrome.muted
   # Put sample volumes on fixture only, make preview clearly readable (no native Windows inference).
   cfg['app_group_assignments'][chid]={'name':'chrome.exe','channel':idx};w.refresh_group_sessions(apply_new=False);w.refresh_channel_apps();w.dashboard_toggle.setChecked(True)
   w.resize(1680,1060);w.app_drawer_title.setText('Media  /  Assigned application group')
   w.app_drawer_message.setText('3 active of 3 assigned apps • Example playback session fixture')
   QApplication.processEvents()
   assert w.grab().save(str(preview)),preview
   # Selected app mode has same independent master and leaves nonselected app untouched.
   w.close_channel_apps();w.app_group_mode='Off';w.update_group_strips()
   before_choice={'endpoint':'media-id','route':key(media),'apps':[opid,chid],'names':{opid:'opera.exe',chid:'chrome.exe'}}
   assert w.persist_playback_mode(idx,before_choice)
   w.open_channel_apps(idx)
   w.volume(idx,50);assert w.group_volume_state(idx)[0]==50 and abs(opera.gain-.12)<=.01 and chrome.gain==.4 and spotify.gain==.5
   w.app_drawer_rows[('media-id',opid)][1].setValue(60);assert opera.gain==.3 and chrome.gain==.4 and w.group_volume_state(idx)[0]==50
   w.volume(idx,100);assert opera.gain==.6 and chrome.gain==.8
   # Return to an ordinary group; explicit Follow Sonar sources switches mapped
   # faders without deleting saved membership or writing levels.
   assert w.persist_playback_mode(idx,None);w.app_group_mode='Alongside endpoints';w.update_group_strips()
   aux=endpoint('aux-id','SteelSeries Sonar - Aux');scan['records'].append(aux);scan['active'][key(aux)]=aux['device'];auxidx=w.visible_mixer_ids()[3];w.refresh_audio_endpoints();cfg['faders'][str(auxidx)]['device']=key(aux);w.fill_combo(w.strips[auxidx][0],key(aux))
   # Current group assignments are saved even when opted into following.
   oldassign=dict(cfg['app_group_assignments']);before_writes=sum(len(v.writes) for v in (opera,chrome,spotify,other,outside))
   QMessageBox.question=lambda *args:QMessageBox.Yes;QMessageBox.information=lambda *args:None
   w.enable_auto_sonar_apps()
   assert w.auto_playback_mode(idx) and w.auto_playback_mode(auxidx) and cfg['app_group_assignments']==oldassign
   assert sum(len(v.writes) for v in (opera,chrome,spotify,other,outside))==before_writes
   assert opid in {r['identity'] for r in w.group_records(idx)}
   # An external move is observed as a new exact render session, with no automatic writes.
   live.remove(('media-id',media['name'],op));op.InstanceIdentifier='opera-aux';live.append(('aux-id',aux['name'],op))
   w.refresh_group_sessions();assert opid not in {r['identity'] for r in w.group_records(idx)} and opid in {r['identity'] for r in w.group_records(auxidx)}
   assert sum(len(v.writes) for v in (opera,chrome,spotify,other,outside))==before_writes
   w.close_channel_apps();w.open_channel_apps(auxidx);assert ('aux-id',opid) in w.app_drawer_rows
   master=w.group_volume_state(auxidx)[0];w.app_drawer_rows[('aux-id',opid)][1].setValue(33);assert opera.gain==.33 and w.group_volume_state(auxidx)[0]==master
   w.stop_channel_sonar_follow();assert not w.auto_playback_mode(auxidx) and cfg['app_group_assignments']==oldassign
   w.close_channel_apps();w.open_channel_apps(idx);w.stop_channel_sonar_follow();assert not w.auto_playback_mode(idx) and cfg['app_group_assignments']==oldassign
   # Group membership removed during action cannot retarget; capture input not eligible.
   token=w.app_drawer_rows[('game-id',chid)][0];cfg['app_group_assignments'].pop(chid);assert not w.apply_channel_app_action(token,'volume',3) and other.gain==.71
   w.close_channel_apps();assert not w.channel_apps_visible();assert len(w.visible_mixer_ids())==6
   assert not fallback.writes and not own.writes and not outside.writes and not media['device'].EndpointVolume.writes
   print('Real Qt startup, six faders, independent group AND selected-app master, 50% product gain, zero master restoration, external read-only, exact-source isolation, membership editor, Sonar Media→Aux follow, no route or fallback writes PASS.')
   print('Preview:',preview)
  except Exception:
   traceback.print_exc();sys.stdout.flush();os._exit(2)
  self.quit()
 QTimer.singleShot(600,check);return original()
QApplication.exec=run_loop
with tempfile.TemporaryDirectory() as tmp:
 os.environ['LOCALAPPDATA']=tmp;os.environ['QT_QPA_PLATFORM']='offscreen'
 # Same real app launch entrypoint supplied by installer.
 try:runpy.run_path(str(pathlib.Path('launch.pyw').resolve()),run_name='__main__')
 except SystemExit as e:sys.exit(e.code)
