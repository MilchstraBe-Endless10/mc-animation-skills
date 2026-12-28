"""Local labels are retrieval cues, not ground truth."""
import sys
from pathlib import Path
import numpy as np
from tokenizers import Tokenizer
from embed import session

GROUPS = {
    'size': {
        '极近或物件特写': 'extreme close up detail of just eyes, hands or a small object filling the frame',
        '脸部近景': 'close up portrait of a character face, a large head filling the frame',
        '半身中景': 'medium shot from the waist up of the characters standing near the camera',
        '全身全景': 'full body shot showing characters from head to feet',
        '环境远景': 'wide distant establishing landscape with tiny figures or no one visible',
        '平面信息': 'a title card or interface screen with text and a logo'
    },
    'pose': {
        '交谈相向': 'two people looking at each other having a conversation face to face',
        '独自注视': 'a single person silently looking straight ahead',
        '背身远望': 'a character seen from behind looking into the distance',
        '持物展示': 'a character holding up an object in their hands',
        '站立列队': 'a crowd or group standing together in a line',
        '走跑跨步': 'a character running or walking with their legs apart in a stride',
        '近身交锋': 'characters fighting and attacking each other in combat',
        '跃起腾空': 'a character jumping or flying through the air',
        '倒卧地面': 'a person lying down flat on the ground or on a bed',
        '坐姿停留': 'someone sitting down on a chair at a table',
        '拥抱搀扶': 'two characters embracing in a hug holding each other close',
        '无明确人物': 'an empty background landscape or a view of objects without people',
        '文字界面': 'titles and credits, a screenshot of a menu with writing on screen',
    },
    'fx': {
        '常规光照': 'a scene under ordinary lighting without visual effects',
        '暗部剪影': 'a shadowy silhouette in almost complete darkness',
        '火焰爆点': 'bright orange fire flames and an explosion with sparks',
        '雾或烟尘': 'thick hazy fog smoke or dust clouds',
        '发光粒子': 'a magical bright glowing aura with light rays and sparkling particles',
        '雨雪点线': 'falling snowflakes or streaks of rain',
        '电弧光束': 'bright electric lightning bolts or a laser beam',
        '文字图层': 'title graphics with large text or a menu'
    }
}


def build(cache):
    tok=Tokenizer.from_file(str(cache/'tokenizer.json'))
    tok.enable_padding(pad_id=49407, pad_token='<|endoftext|>')
    model=session(cache/'text_model_quantized.onnx',2)
    text=[x for block in GROUPS.values() for x in block.values()]
    bank=[]
    for prefix in ['a Minecraft animation still showing ', 'a cinematic shot of ']:
        enc=tok.encode_batch([prefix+x for x in text])
        ids=np.asarray([x.ids for x in enc],dtype='int64')
        assert ids[0,0]==49406 and 49407 in ids[0]
        a=model.run(None,{'input_ids':ids})[0]
        bank.append(a/np.linalg.norm(a,axis=1,keepdims=True))
    z=np.mean(bank,axis=0)
    np.save(cache/'labels.npy',z/np.linalg.norm(z,axis=1,keepdims=True))


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache',type=Path)
    build(parser.parse_args().cache)
