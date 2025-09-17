from instaloader import Instaloader
from instaloader.__main__ import _main

loader = Instaloader(sleep=not args.no_sleep, quiet=args.quiet, user_agent=args.user_agent,
                         dirname_pattern=args.dirname_pattern, filename_pattern=args.filename_pattern,
                         download_pictures=not args.no_pictures,
                         download_videos=not args.no_videos, download_video_thumbnails=not args.no_video_thumbnails,
                         download_geotags=args.geotags,
                         download_comments=args.comments, save_metadata=not args.no_metadata_json,
                         compress_json=not args.no_compress_json,
                         post_metadata_txt_pattern=post_metadata_txt_pattern,
                         storyitem_metadata_txt_pattern=storyitem_metadata_txt_pattern,
                         max_connection_attempts=args.max_connection_attempts,
                         request_timeout=args.request_timeout,
                         resume_prefix=resume_prefix,
                         check_resume_bbd=not args.use_aged_resume_files,
                         slide=args.slide,
                         fatal_status_codes=args.abort_on,
                         iphone_support=not args.no_iphone,
                         title_pattern=args.title_pattern,
                         sanitize_paths=args.sanitize_paths)

_main()