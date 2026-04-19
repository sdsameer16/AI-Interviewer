import React, { useEffect, useRef, useState } from 'react';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8001';
const WS_URL = `${API_BASE_URL.replace(/^http/, 'ws')}/ws/avatar`;
const FALLBACK_AVATAR_URL = `${API_BASE_URL}/assets/avatar_face.jpeg`;

const RealtimeAvatar = ({ onStreamReady, text }) => {
    const videoRef = useRef(null);
    const [isConnected, setIsConnected] = useState(false);
    const [error, setError] = useState('');
    const [hasStreamData, setHasStreamData] = useState(false);

    useEffect(() => {
        const ws = new WebSocket(WS_URL);
        const mediaSource = new MediaSource();
        
        if (videoRef.current) {
            videoRef.current.src = URL.createObjectURL(mediaSource);
        }

        mediaSource.addEventListener('sourceopen', () => {
            // Correct MIME type for H.264 video, which is common for streaming.
            // You might need to adjust this based on what D-ID streams.
            const sourceBuffer = mediaSource.addSourceBuffer('video/mp4; codecs="avc1.42E01E"');
            
            ws.onmessage = (event) => {
                if (event.data instanceof Blob) {
                    setHasStreamData(true);
                    event.data.arrayBuffer().then(buffer => {
                        if (sourceBuffer.updating === false) {
                            try {
                                sourceBuffer.appendBuffer(buffer);
                            } catch (e) {
                                console.error("Error appending buffer:", e);
                            }
                        }
                    });
                }
            };
        });

        ws.onopen = () => {
            console.log('WebSocket connected for real-time avatar.');
            setIsConnected(true);
            setError('');
            if(onStreamReady) onStreamReady(true);
        };

        ws.onclose = (event) => {
            console.log('WebSocket disconnected.', event.reason);
            setIsConnected(false);
            if (mediaSource.readyState === "open") {
                try {
                    mediaSource.endOfStream();
                } catch (e) {
                    console.error("Error ending stream:", e);
                }
            }
            if(onStreamReady) onStreamReady(false);
        };

        ws.onerror = (err) => {
            console.error('WebSocket error:', err);
            setError('Realtime stream unavailable. Showing fallback avatar.');
            setIsConnected(false);
            if(onStreamReady) onStreamReady(false);
        };

        return () => {
            ws.close();
        };
    }, [onStreamReady]);

    useEffect(() => {
        const speakWithAvatar = async () => {
            if (!text || !isConnected) {
                return;
            }

            try {
                await fetch(`${API_BASE_URL}/avatar/say`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ text })
                });
            } catch (e) {
                console.warn('Avatar speech trigger failed:', e);
            }
        };

        speakWithAvatar();
    }, [text, isConnected]);

    return (
        <div>
            {error && <p style={{ color: '#fbbf24' }}>{error}</p>}

            {hasStreamData ? (
                <video ref={videoRef} autoPlay playsInline style={{ width: '100%', maxWidth: '500px', borderRadius: '10px' }} />
            ) : (
                <img
                    src={FALLBACK_AVATAR_URL}
                    alt="Interview avatar"
                    style={{ width: '100%', maxWidth: '500px', borderRadius: '10px', objectFit: 'cover' }}
                />
            )}

            {!isConnected && !error && <p>Connecting to avatar...</p>}
        </div>
    );
};

export default RealtimeAvatar;
