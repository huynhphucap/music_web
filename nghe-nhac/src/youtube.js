// Trình phát chính thức của YouTube (IFrame Player API). Chỉ tải khi người dùng bấm nghe một bài YouTube.
// Quy định của YouTube: khung video phải hiện trên trang, tối thiểu 200x200, không bị che.
let api
let ready
let player

function loadApi() {
	return api ??= new Promise((ok, fail) => {
		const stop = () => { api = null; fail(new Error('youtube')) }
		const timer = setTimeout(stop, 12000)
		window.onYouTubeIframeAPIReady = () => { clearTimeout(timer); ok(window.YT) }
		const tag = document.createElement('script')
		tag.src = 'https://www.youtube.com/iframe_api'
		tag.onerror = () => { clearTimeout(timer); tag.remove(); stop() }
		document.head.append(tag)
	})
}

function create(box, on) {
	return ready ??= loadApi().then(YT => new Promise(ok => {
		const spot = document.createElement('div')
		box.replaceChildren(spot)
		player = new YT.Player(spot, {
			width: '100%', height: '100%', host: 'https://www.youtube-nocookie.com',
			playerVars: { playsinline: 1, rel: 0, origin: location.origin },
			events: {
				onReady: () => ok(player),
				onStateChange: e => on.state(e.data),
				onError: e => on.error(e.data),
				onAutoplayBlocked: () => on.blocked(),
			},
		})
	})).catch(e => { ready = null; throw e })
}

export const youtube = {
	create,
	get up() { return !!player?.getPlayerState },
	load: id => player.loadVideoById(id),
	play: () => player.playVideo(),
	pause: () => player?.pauseVideo?.(),
	stop: () => player?.stopVideo?.(),
	seek: sec => player?.seekTo?.(sec, true),
	volume: v => player?.setVolume?.(Math.round(v * 100)),
	time: () => player?.getCurrentTime?.() ?? 0,
	duration: () => player?.getDuration?.() ?? 0,
	id: () => player?.getVideoData?.()?.video_id,
}
