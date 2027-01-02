# critic.py: a pair of ears. CLAP (sound against words) tells how much a sound is like a description; used to compare mixes of the giant's voice, never as the last word
import numpy as np,torch,librosa
from transformers import ClapModel,ClapProcessor
_m=None
T=dict(man='a single man speaking in a low voice with reverb',demon='one demon speaking',growl='a monster growling',many='a horrifying monster made of many voices screaming words in unison',agony='a crowd of men and women screaming in agony',robot='a glitching robot voice',glitch='digital glitch and stutter sounds',wall='a loud distorted noise wall',noise='white noise',scary='scary horror game monster voice',roar='an angry beast roaring',possessed='demonic possessed voices screaming',legion='hundreds of demons speaking at once')
def ready(name='laion/clap-htsat-unfused'):
    global _m
    if _m is None:
        m=ClapModel.from_pretrained(name).eval();P=ClapProcessor.from_pretrained(name)
        with torch.no_grad():t=m.get_text_features(**P(text=list(T.values()),return_tensors='pt',padding=True));t=t if torch.is_tensor(t) else t.pooler_output
        _m=(m,P,(t/t.norm(dim=-1,keepdim=True)))
    return _m
def hear(y,sr=44100):
    """how much it is like each description"""
    m,P,t=ready();x=y if y.ndim==1 else y.mean(1);x=librosa.resample(x.astype('f4'),orig_sr=sr,target_sr=48000);x=x/np.abs(x).max()*.9
    with torch.no_grad():e=m.get_audio_features(**P(audio=[x],sampling_rate=48000,return_tensors='pt'));e=e if torch.is_tensor(e) else e.pooler_output
    return dict(zip(T,((e/e.norm(dim=-1,keepdim=True))@t.T)[0].numpy().round(3).tolist()))
def show(R):
    print(' '*14,' '.join(k.rjust(9) for k in T))
    for n,r in R.items():print(n.ljust(14),' '.join(f'{r[k]:9.2f}' for k in T))
