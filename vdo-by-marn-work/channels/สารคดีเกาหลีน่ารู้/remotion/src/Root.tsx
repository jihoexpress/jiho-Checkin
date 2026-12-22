import {Composition} from 'remotion';
import {Short, ShortProps} from './Short';

const FPS = 30;
const demo: ShortProps = {title: 'ตัวอย่าง', channel: 'สารคดีเกาหลีน่ารู้', audio: '', total: 3, shots: []};

export const RemotionRoot = () => (
  <Composition
    id="Short"
    component={Short}
    width={1080}
    height={1920}
    fps={FPS}
    durationInFrames={90}
    defaultProps={demo}
    calculateMetadata={({props}) => ({durationInFrames: Math.ceil(props.total * FPS)})}
  />
);
