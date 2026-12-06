<script def>
{"navigationBarTitleText":"Lab Handoff"}
</script>
<script setup>
const steps = [
  {title: '1 / 3   INSPECT', detail: 'Look at the caps. Count the markers.'},
  {title: '2 / 3   COMPARE', detail: 'Kit checklist: one red and one black.'},
  {title: '3 / 3   HAND OFF', detail: 'Tell the reviewer: complete, missing, or unclear.'}
];
export default {
  data: {index: 0, title: steps[0].title, detail: steps[0].detail},
  advance() {
    const index = (this.data.index + 1) % steps.length;
    this.setData({index, title: steps[index].title, detail: steps[index].detail});
  },
  onKeyUp(event) {
    if (event.code === 'Enter') {
      event.preventDefault();
      this.advance();
    }
  }
};
</script>
<page>
  <view class="sheet">
    <text class="label">LAB HANDOFF</text>
    <text class="title">{{ title }}</text>
    <text class="detail">{{ detail }}</text>
    <text class="hint" bindtap="advance">Next step  ›</text>
  </view>
</page>
<style>
.sheet {display:flex;flex-direction:column;padding:24px;color:#40ff5e;}
.label {font-size:18px;margin-bottom:12px;}
.title {font-size:32px;margin-bottom:10px;}
.detail {font-size:24px;margin-bottom:14px;}
.hint {font-size:20px;}
</style>
